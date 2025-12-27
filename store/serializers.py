from rest_framework import serializers
from .models import (UserProfile, Category, Country, Director, Actor,
                     Genre, Movie, MovieLanguages, Moments,
                     Rating, Review, ReviewLike, Favorite, FavoriteMovie, History)


from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'phone_number', )
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user




class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'avatar']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id','country_name']


class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name']

class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'director_name']


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']



class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'actor_name']



class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'genre_name']



class GenreNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']


class MovieListSerializer(serializers.ModelSerializer):
    year = serializers.DateField(format='%Y')
    country = CountrySerializer(many=True)
    genre = GenreNameSerializer(many=True)

    class Meta:
        model = Movie
        fields = ['id', 'movie_image', 'movie_name', 'year',
                  'country', 'genre', 'status_movie']



class MomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie_moments']


class MovieLanguagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['Language', 'video', 'movie']


class RatingSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer()
    class Meta:
        model = Rating
        fields = ['id', 'user', 'movie', 'stars']


class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    count_like = serializers.SerializerMethodField()
    class Meta:
        model = Review
        fields = ['user', 'movie', 'comment', 'parent_movie', 'created_date', 'count_like']


    def count_like(self,obj):
        return obj.count_like()

class ReviewLikeSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReviewLike
        fields = ['id', 'user', 'review', 'like']


class CategoryDetailSerializer(serializers.ModelSerializer):
    genres = GenreListSerializer(read_only=True, many=True)

    class Meta:
        model = Category
        fields = ['category_name', 'genres']



class CountryDetailSerializer(serializers.ModelSerializer):
    country_movie = MovieListSerializer(read_only=True, many=True)
    class Meta:
        model = Country
        fields = ['country_name', 'country_movie']

class GenreDetailSerializer(serializers.ModelSerializer):
    movie_genre = MovieListSerializer()
    class Meta:
        model = Genre
        fields = ['genre_name', 'movie_genre']



class MovieDetailSerializer(serializers.ModelSerializer):
    year = serializers.DateField(format='%d-%m_Y')
    country = CountrySerializer(many=True)
    genre = GenreListSerializer(many=True)
    director = DirectorSerializer(many=True)
    actor = ActorSerializer(many=True)
    movie_videos = MovieLanguagesSerializer(many=True, read_only=True)
    movie_review = ReviewSerializer(read_only=True, many=True)
    get_avarage_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['movie_name', 'year', 'country',
                  'director', 'actor', 'genre', 'types',
                  'movie_time', 'description', 'movie_trailer',
                  'movie_image', 'status_movie',
                  'movie_videos', 'get_avarage_rating', 'get_count_people', 'movie_review']

    def get_avarage_rating(self,obj):
        return obj.get_avarage_rating


    def get_count_people(self,obj):
        return obj.get_count_people




class DirectorDetailSerializer(serializers.ModelSerializer):
    director_movie = MovieListSerializer(read_only=True, many=True)
    class Meta:
        model = Director
        fields = ['director_name', 'director_bio', 'director_age',
                  'director_image', 'director_movie']


class ActorDetailSerializer(serializers.ModelSerializer):
    actor_movie = MovieListSerializer(read_only=True, many=True)
    class Meta:
        model = Actor
        fields = ['actor_name', 'actor_bio', 'actor_age',
                  'actor_image', 'actor_movie']




class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'


class FavoriteMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'


class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'