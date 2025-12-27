from django.contrib import admin
from .models import IPO


@admin.register(IPO)
class IPOAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'status', 'open_date', 'close_date', 'listing_date')
    list_filter = ('status', 'issue_type')
    search_fields = ('company_name',)
    ordering = ('-open_date',)
    readonly_fields = ('listing_gain', 'current_return')
    
    fieldsets = (
        ('Company Information', {
            'fields': ('company_name', 'logo')
        }),
        ('IPO Details', {
            'fields': ('price_band', 'open_date', 'close_date', 'issue_size', 'issue_type', 'status')
        }),
        ('Listing Information', {
            'fields': ('listing_date', 'ipo_price', 'listing_price', 'current_market_price', 'listing_gain', 'current_return')
        }),
        ('Documents', {
            'fields': ('rhp_pdf', 'drhp_pdf')
        }),
    )
