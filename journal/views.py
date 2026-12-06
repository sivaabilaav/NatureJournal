
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Count, Q
from django.http import JsonResponse
from django.utils.dateparse import parse_date

from .models import (
    Category,
    Article,
    CommunityPost,
    CommunityComment,
    ExploreDiscovery,
    SavedStory
)

from .forms import CommunityPostForm


# ==========================================
# EXPLORE PAGE
# ==========================================

def article_list(request):

    discoveries = ExploreDiscovery.objects.select_related(
        'category'
    ).order_by('-created_at')

    context = {
        'discoveries': discoveries,
    }

    return render(
        request,
        'journal/article_list.html',
        context
    )


# ==========================================
# ARTICLE DETAIL PAGE
# ==========================================

def article_detail(request, slug):

    article = get_object_or_404(
        Article,
        slug=slug,
        is_published=True
    )

    return render(
        request,
        'journal/article_detail.html',
        {'article': article}
    )


# ==========================================
# CATEGORY DETAIL PAGE
# ==========================================

def category_detail(request, slug):

    category = get_object_or_404(
        Category,
        slug=slug
    )

    articles = Article.objects.filter(
        category=category,
        is_published=True
    ).order_by('-created_at')

    context = {
        'category': category,
        'articles': articles,
    }

    return render(
        request,
        'journal/category_detail.html',
        context
    )


# ==========================================
# CREATE COMMUNITY STORY
# ==========================================

@login_required
def create_community_post(request):

    if request.method == 'POST':

        form = CommunityPostForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            community_post = form.save(commit=False)
            community_post.author = request.user
            community_post.save()

            messages.success(
                request,
                'Your nature story has been submitted for approval!',
                extra_tags='story_create'
            )

            return redirect('create_community_post')

    else:
        form = CommunityPostForm()

    context = {
        'form': form,
    }

    return render(
        request,
        'journal/create_community_post.html',
        context
    )


# ==========================================
# COMMUNITY FEED + SEARCH + ADVANCED FILTERS
# ==========================================

def community_feed(request):

    search_query = request.GET.get('q', '').strip()
    location_query = request.GET.get('location', '').strip()
    visit_date = request.GET.get('visit_date', '').strip()

    # SHOW ONLY APPROVED STORIES
    community_posts = CommunityPost.objects.filter(
        status='approved'
    )

    # SEARCH BY TITLE, LOCATION AND AUTHOR
    if search_query:

        community_posts = community_posts.filter(
            Q(title__icontains=search_query) |
            Q(location__icontains=search_query) |
            Q(author__username__icontains=search_query)
        )

    # FILTER BY LOCATION
    if location_query:

        community_posts = community_posts.filter(
            location__icontains=location_query
        )

    # FILTER BY VISIT DATE
    if visit_date:

        parsed_visit_date = parse_date(visit_date)

        if parsed_visit_date:

            community_posts = community_posts.filter(
                visit_date=parsed_visit_date
            )

    # GET AVAILABLE LOCATIONS FOR FILTER SUGGESTIONS
    location_options = CommunityPost.objects.filter(
        status='approved'
    ).exclude(
        location=''
    ).values_list(
        'location',
        flat=True
    ).distinct().order_by('location')

    # OPTIMIZE STORY DATA
    community_posts = community_posts.select_related(
        'author'
    ).prefetch_related(
        'comments__user'
    ).annotate(
        total_likes=Count('likes', distinct=True),
        total_comments=Count('comments', distinct=True)
    ).order_by('-created_at')

    # CHECK USER LIKE AND SAVE STATUS
    if request.user.is_authenticated:

        saved_post_ids = set(
            SavedStory.objects.filter(
                user=request.user
            ).values_list(
                'community_post_id',
                flat=True
            )
        )

        for post in community_posts:

            post.user_has_liked = post.likes.filter(
                pk=request.user.pk
            ).exists()

            post.user_has_saved = post.pk in saved_post_ids

    context = {
        'community_posts': community_posts,
        'search_query': search_query,
        'location_query': location_query,
        'visit_date': visit_date,
        'location_options': location_options,
    }

    return render(
        request,
        'journal/community_feed.html',
        context
    )


# ==========================================
# LIKE / UNLIKE COMMUNITY STORY
# ==========================================

@login_required
@require_POST
def toggle_community_like(request, pk):

    community_post = get_object_or_404(
        CommunityPost,
        pk=pk,
        status='approved'
    )

    if community_post.likes.filter(
        pk=request.user.pk
    ).exists():

        community_post.likes.remove(request.user)
        liked = False

    else:

        community_post.likes.add(request.user)
        liked = True

    total_likes = community_post.likes.count()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':

        return JsonResponse({
            'liked': liked,
            'total_likes': total_likes,
        })

    return redirect(
        f'/community/#community-post-{community_post.pk}'
    )


# ==========================================
# SAVE / REMOVE COMMUNITY STORY
# ==========================================

@login_required
@require_POST
def toggle_saved_story(request, pk):

    community_post = get_object_or_404(
        CommunityPost,
        pk=pk,
        status='approved'
    )

    saved_story = SavedStory.objects.filter(
        user=request.user,
        community_post=community_post
    )

    if saved_story.exists():

        saved_story.delete()
        saved = False

    else:

        SavedStory.objects.create(
            user=request.user,
            community_post=community_post
        )

        saved = True

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':

        return JsonResponse({
            'saved': saved,
        })

    return redirect(
        f'/community/#community-post-{community_post.pk}'
    )


# ==========================================
# ADD COMMUNITY COMMENT
# ==========================================

@login_required
@require_POST
def add_community_comment(request, pk):

    community_post = get_object_or_404(
        CommunityPost,
        pk=pk,
        status='approved'
    )

    content = request.POST.get('content', '').strip()

    if not content:

        messages.error(
            request,
            'Please write a comment before submitting.',
            extra_tags='comment'
        )

    elif len(content) > 500:

        messages.error(
            request,
            'Your comment cannot exceed 500 characters.',
            extra_tags='comment'
        )

    else:

        CommunityComment.objects.create(
            community_post=community_post,
            user=request.user,
            content=content
        )

        messages.success(
            request,
            'Your comment has been posted!',
            extra_tags='comment'
        )

    return redirect(
        f'/community/#community-post-{community_post.pk}'
    )


# ==========================================
# DELETE COMMUNITY COMMENT
# ==========================================

@login_required
@require_POST
def delete_community_comment(request, pk):

    comment = get_object_or_404(
        CommunityComment,
        pk=pk,
        user=request.user
    )

    community_post_id = comment.community_post.pk

    comment.delete()

    messages.success(
        request,
        'Your comment has been deleted.',
        extra_tags='comment'
    )

    return redirect(
        f'/community/#community-post-{community_post_id}'
    )


# ==========================================
# MY WISHLIST
# ==========================================

@login_required
def my_wishlist(request):

    saved_stories = SavedStory.objects.filter(
        user=request.user,
        community_post__status='approved'
    ).select_related(
        'community_post',
        'community_post__author'
    ).order_by('-saved_at')

    context = {
        'saved_stories': saved_stories,
    }

    return render(
        request,
        'journal/my_wishlist.html',
        context
    )


# ==========================================
# MY CONTRIBUTIONS
# ==========================================

@login_required
def my_contributions(request):

    community_posts = CommunityPost.objects.filter(
        author=request.user
    ).order_by('-created_at')

    context = {
        'community_posts': community_posts,
    }

    return render(
        request,
        'journal/my_contributions.html',
        context
    )


# ==========================================
# EDIT COMMUNITY STORY
# ==========================================

@login_required
def edit_community_post(request, pk):

    community_post = get_object_or_404(
        CommunityPost,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':

        form = CommunityPostForm(
            request.POST,
            request.FILES,
            instance=community_post
        )

        if form.is_valid():

            updated_post = form.save(commit=False)

            # Send edited stories for admin review again.
            updated_post.status = 'pending'

            updated_post.save()

            messages.success(
                request,
                'Your story has been updated and submitted for approval!',
                extra_tags='contribution_edit'
            )

            return redirect('my_contributions')

    else:

        form = CommunityPostForm(
            instance=community_post
        )

    context = {
        'form': form,
        'community_post': community_post,
    }

    return render(
        request,
        'journal/edit_community_post.html',
        context
    )


# ==========================================
# DELETE COMMUNITY STORY
# ==========================================

@login_required
def delete_community_post(request, pk):

    community_post = get_object_or_404(
        CommunityPost,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':

        community_post.delete()

        messages.success(
            request,
            'Your nature story has been deleted successfully!',
            extra_tags='contribution_delete'
        )

        return redirect('my_contributions')

    context = {
        'community_post': community_post,
    }

    return render(
        request,
        'journal/delete_community_post.html',
        context
    )
