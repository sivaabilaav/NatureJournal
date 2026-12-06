
from django.contrib import admin, messages
from .models import Category, Article, CommunityPost, ExploreDiscovery


# Category Admin
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('created_at',)


# Article Admin
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'is_published',
        'created_at',
    )

    list_filter = ('category', 'is_published', 'created_at')
    search_fields = ('title', 'content')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)


# Community Post Moderation
@admin.register(CommunityPost)
class CommunityPostAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'author',
        'location',
        'visit_date',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'title',
        'author__username',
        'location',
        'experience',
    )

    readonly_fields = ('created_at', 'updated_at')

    list_editable = ('status',)

    ordering = ('-created_at',)

    date_hierarchy = 'created_at'

    list_per_page = 15

    actions = ['approve_stories', 'reject_stories']

    # Approve Selected Stories
    @admin.action(description='Approve selected stories')
    def approve_stories(self, request, queryset):
        updated = queryset.update(status='approved')

        self.message_user(
            request,
            f'{updated} stor(y/ies) approved successfully.',
            messages.SUCCESS
        )

    # Reject Selected Stories
    @admin.action(description='Reject selected stories')
    def reject_stories(self, request, queryset):
        updated = queryset.update(status='rejected')

        self.message_user(
            request,
            f'{updated} stor(y/ies) rejected.',
            messages.WARNING
        )


# Explore Discovery Admin
@admin.register(ExploreDiscovery)
class ExploreDiscoveryAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'created_at',
    )

    list_filter = ('category', 'created_at')

    search_fields = ('title', 'description')

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)
