
from django.urls import path

from . import views


urlpatterns = [

    # Explore page
    path(
        'articles/',
        views.article_list,
        name='article_list'
    ),

    # Individual article
    path(
        'articles/<slug:slug>/',
        views.article_detail,
        name='article_detail'
    ),

    # Category page
    path(
        'category/<slug:slug>/',
        views.category_detail,
        name='category_detail'
    ),

    # Create community story
    path(
        'community/create/',
        views.create_community_post,
        name='create_community_post'
    ),

    # Community Feed
    path(
        'community/',
        views.community_feed,
        name='community_feed'
    ),

    # Like / Unlike community story
    path(
        'community/like/<int:pk>/',
        views.toggle_community_like,
        name='toggle_community_like'
    ),

    # Save / Remove community story
    path(
        'community/save/<int:pk>/',
        views.toggle_saved_story,
        name='toggle_saved_story'
    ),

    # Add community comment
    path(
        'community/comment/add/<int:pk>/',
        views.add_community_comment,
        name='add_community_comment'
    ),

    # Delete community comment
    path(
        'community/comment/delete/<int:pk>/',
        views.delete_community_comment,
        name='delete_community_comment'
    ),

    # My Wishlist
    path(
        'community/my-wishlist/',
        views.my_wishlist,
        name='my_wishlist'
    ),

    # My Contributions
    path(
        'community/my-contributions/',
        views.my_contributions,
        name='my_contributions'
    ),

    # Edit community story
    path(
        'community/edit/<int:pk>/',
        views.edit_community_post,
        name='edit_community_post'
    ),

    # Delete community story
    path(
        'community/delete/<int:pk>/',
        views.delete_community_post,
        name='delete_community_post'
    ),

]
