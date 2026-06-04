from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import stripe
import uuid
from cart.cart import Cart
from .models import Order, OrderItem
from .forms import OrderCreateForm


@login_required
def checkout(request):
    """Checkout page with order form"""
    cart = Cart(request)
    
    if len(cart) == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:cart_detail')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.order_number = str(uuid.uuid4().hex[:12].upper())
            order.total_amount = cart.get_total_price()
            order.save()
            
            # Create order items
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            
            # Store order ID in session for payment
            request.session['order_id'] = order.id
            return redirect('orders:payment')
    else:
        # Pre-fill form with user data
        initial_data = {
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
        }
        form = OrderCreateForm(initial=initial_data)
    
    context = {
        'cart': cart,
        'form': form,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def payment(request):
    """Payment page with Stripe"""
    order_id = request.session.get('order_id')
    if not order_id:
        messages.error(request, 'No order found.')
        return redirect('cart:cart_detail')
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Setup Stripe
    stripe.api_key = settings.STRIPE_SECRET_KEY
    
    try:
        # Create Stripe payment intent
        intent = stripe.PaymentIntent.create(
            amount=int(order.total_amount * 100),  # Convert to cents
            currency='usd',
            metadata={
                'order_id': order.id,
                'order_number': order.order_number
            }
        )
        order.stripe_payment_intent = intent.id
        order.save()
        
        context = {
            'order': order,
            'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
            'client_secret': intent.client_secret,
        }
        return render(request, 'orders/payment.html', context)
    
    except Exception as e:
        messages.error(request, f'Payment error: {str(e)}')
        return redirect('orders:checkout')


@login_required
def payment_success(request):
    """Payment success page"""
    order_id = request.session.get('order_id')
    if not order_id:
        return redirect('store:home')
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order.payment_status = 'completed'
    order.status = 'processing'
    order.save()
    
    # Clear cart and session
    cart = Cart(request)
    cart.clear()
    del request.session['order_id']
    
    messages.success(request, f'Order {order.order_number} placed successfully!')
    
    return render(request, 'orders/payment_success.html', {'order': order})


@login_required
def order_detail(request, order_number):
    """Order detail page"""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@csrf_exempt
def stripe_webhook(request):
    """Stripe webhook handler"""
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return JsonResponse({'error': 'Invalid payload'}, status=400)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({'error': 'Invalid signature'}, status=400)
    
    if event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']
        order_id = payment_intent['metadata'].get('order_id')
        
        if order_id:
            try:
                order = Order.objects.get(id=order_id)
                order.payment_status = 'completed'
                order.status = 'processing'
                order.save()
            except Order.DoesNotExist:
                pass
    
    return JsonResponse({'status': 'success'})
