from django.urls import path, include
from .views import (UserProfileViewSet, CategoryListAPIView, CategoryDetailAPIView,
                    CountryAPIView, CountryDetailView, DirectorListAPIView,
                    DirectorDetailView, ActorListAPIView, ActorDetailView,
                    GenreListAPIView, GenreDetailAPIView,
                    MovieListAPIView, MovieDetailAPIView,
                    MovieLanguagesViewSet, MomentsViewSet, RatingViewSet,
                    FavoriteViewSet, FavoriteMovieViewSet,
                    HistoryViewSet, RegisterView, LoginView, LogoutView    )

from rest_framework import routers
router = routers.SimpleRouter()

router.register(r'profile', UserProfileViewSet)
router.register(r'movie_languages', MovieLanguagesViewSet)
router.register(r'moments', MomentsViewSet)
router.register(r'rating', RatingViewSet)
router.register(r'favorite', FavoriteViewSet)
router.register(r'favorite_movie', FavoriteMovieViewSet)
router.register(r'history', HistoryViewSet)


urlpatterns = [
    path('', include(router.urls)),

    path('register', RegisterView.as_view(), name='registrations'),
    path('login', LoginView.as_view(), name = 'login'),
    path('logout', LogoutView.as_view(), name = 'logout'),

    path('movie/', MovieListAPIView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailAPIView.as_view(), name='movie_detail'),
    path('country/', CountryAPIView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailView.as_view(), name='country_detail'),
    path('director/', DirectorListAPIView.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailView.as_view(), name='director_detail'),
    path('actor/', ActorListAPIView.as_view(), name='actor_list'),
    path('actor/<int:pk>/', ActorDetailView.as_view(), name='actor_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('genre/', GenreListAPIView.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailAPIView.as_view(), name='genre_detail'),

]