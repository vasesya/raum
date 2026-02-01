from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import Product, Category

class ProductListView(ListView):
    model = Product
    template_name = 'catalog/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        queryset = Product.objects.filter(in_stock=True)
        
        # Search Filter
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) | 
                Q(description__icontains=search_query)
            )

        # Category Filter
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
            
        # Material Filter
        frame_material = self.request.GET.get('frame_material')
        if frame_material:
            queryset = queryset.filter(frame_material=frame_material)
            
        # Color Filter
        lens_color = self.request.GET.get('lens_color')
        if lens_color:
            queryset = queryset.filter(lens_color=lens_color)
            
        # Sorting
        sort = self.request.GET.get('sort')
        if sort == 'price_asc':
            queryset = queryset.order_by('price')
        elif sort == 'price_desc':
            queryset = queryset.order_by('-price')
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['current_category_slug'] = self.request.GET.get('category')
        context['current_search'] = self.request.GET.get('search')
        
        # Filter Options
        context['frame_materials'] = Product.objects.exclude(frame_material='').values_list('frame_material', flat=True).distinct().order_by('frame_material')
        context['lens_colors'] = Product.objects.exclude(lens_color='').values_list('lens_color', flat=True).distinct().order_by('lens_color')
        
        # Current Filters (for retaining state if needed, though Alpine/HTMX might handle it)
        context['current_sort'] = self.request.GET.get('sort')
        context['current_material'] = self.request.GET.get('frame_material')
        context['current_color'] = self.request.GET.get('lens_color')
        
        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
