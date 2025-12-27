from .models import  Category, Country, Director, Actor, Genre, Movie, MovieLanguages
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name', )

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name', )

@register(Director)
class DirectorTranslationOptions(TranslationOptions):
    fields = ('director_name', 'director_bio')

@register(Actor)
class ActorTranslationOptions(TranslationOptions):
    fields = ('actor_name', 'actor_bio')

@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name', )

@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('movie_name', 'slogan', 'description')

@register(MovieLanguages)
class MovieLanguagesTranslationOptions(TranslationOptions):
    fields = ('Language', )
