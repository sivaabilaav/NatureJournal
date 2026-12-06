
from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User


# Nature Journal Categories
class Category(models.Model):

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


# Nature Articles
class Article(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='articles'
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)

    excerpt = models.TextField(max_length=300, blank=True)
    content = models.TextField()

    cover_image = models.ImageField(upload_to='articles/')

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        if not self.slug:
            base_slug = slugify(self.title) or 'article'
            unique_slug = base_slug
            counter = 1

            while Article.objects.filter(slug=unique_slug).exists():
                unique_slug = f'{base_slug}-{counter}'
                counter += 1

            self.slug = unique_slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


# Community Posts created by registered users
class CommunityPost(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='community_posts'
    )

    title = models.CharField(max_length=200)

    image = models.ImageField(upload_to='community/')

    experience = models.TextField()

    location = models.CharField(max_length=200, blank=True)

    visit_date = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )

    # Users who liked this community story
    likes = models.ManyToManyField(
        User,
        related_name='liked_community_posts',
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def total_likes(self):
        return self.likes.count()


# Wishlist / Saved Community Stories
class SavedStory(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='saved_stories'
    )

    community_post = models.ForeignKey(
        CommunityPost,
        on_delete=models.CASCADE,
        related_name='saved_by_users'
    )

    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        unique_together = ('user', 'community_post')

        ordering = ['-saved_at']

        verbose_name = 'Saved Story'
        verbose_name_plural = 'Saved Stories'

    def __str__(self):
        return f'{self.user.username} - {self.community_post.title}'


# Explore Page Discoveries
class ExploreDiscovery(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='explore_discoveries'
    )

    title = models.CharField(max_length=200)

    description = models.TextField(max_length=300)

    image = models.ImageField(upload_to='explore/')

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Explore Discovery"
        verbose_name_plural = "Explore Discoveries"

    def __str__(self):
        return self.title

# Comments on Community Stories
class CommunityComment(models.Model):

    community_post = models.ForeignKey(
        CommunityPost,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='community_comments'
    )

    content = models.TextField(max_length=500)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Community Comment'
        verbose_name_plural = 'Community Comments'

    def __str__(self):
        return f'{self.user.username} - {self.community_post.title}'
