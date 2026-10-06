from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from products.models import ProductCategory, Product

def product_list(request):
    category_slug = request.GET.get('category', '').strip()
    search_query = request.GET.get('q', '').strip()
    
    categories = ProductCategory.objects.filter(is_active=True).order_by('display_order')
    products = Product.objects.filter(is_active=True).select_related('category')
    total_active_count = products.count()

    selected_category = None
    if category_slug:
        selected_category = ProductCategory.objects.filter(slug=category_slug, is_active=True).first()
        if selected_category:
            products = products.filter(category=selected_category)

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(short_description__icontains=search_query) |
            Q(detailed_description__icontains=search_query) |
            Q(applications__icontains=search_query) |
            Q(oem_platforms__icontains=search_query) |
            Q(tier1_customer__icontains=search_query)
        )

    products = products.order_by('display_order', 'name')

    context = {
        'categories': categories,
        'products': products,
        'total_active_count': total_active_count,
        'selected_category': selected_category,
        'search_query': search_query,
        'active_page': 'products',
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product.objects.select_related('category').prefetch_related('additional_images'), slug=slug, is_active=True)
    related_products = Product.objects.filter(category=product.category, is_active=True).exclude(id=product.id)[:3]

    context = {
        'product': product,
        'related_products': related_products,
        'active_page': 'products',
    }
    return render(request, 'products/product_detail.html', context)
