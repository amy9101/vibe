from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Post, Comment, Like
from .forms import PostForm, CommentForm


def post_list(request):
    posts = Post.objects.select_related('author').prefetch_related('likes', 'comments')
    return render(request, 'board/list.html', {'posts': posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    Post.objects.filter(pk=pk).update(views=post.views + 1)
    comments = post.comments.filter(parent=None).prefetch_related('replies__author')
    comment_form = CommentForm()
    is_liked = post.likes.filter(user=request.user).exists() if request.user.is_authenticated else False
    return render(request, 'board/detail.html', {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'is_liked': is_liked,
    })


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, '게시글이 등록되었습니다.')
            return redirect('board:detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'board/form.html', {'form': form, 'action': '등록'})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, '게시글이 수정되었습니다.')
            return redirect('board:detail', pk=pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'board/form.html', {'form': form, 'action': '수정'})


@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == 'POST':
        post.delete()
        messages.success(request, '게시글이 삭제되었습니다.')
        return redirect('board:list')
    return render(request, 'board/confirm_delete.html', {'post': post})


@login_required
def post_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True
    return JsonResponse({'liked': liked, 'count': post.like_count()})


@login_required
def comment_create(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            parent_id = request.POST.get('parent_id')
            if parent_id:
                comment.parent = get_object_or_404(Comment, pk=parent_id)
            comment.save()
    return redirect('board:detail', pk=pk)


@login_required
def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk, author=request.user)
    post_pk = comment.post.pk
    if request.method == 'POST':
        comment.delete()
    return redirect('board:detail', pk=post_pk)
