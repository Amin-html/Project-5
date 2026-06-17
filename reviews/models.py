# from django.db import models
# from movies.models import Movie
#
# class Review(models.Model):
#     # user = models.ForeignKey(User, on_delete=models.CASCADE)
#     movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
#     rating = models.IntegerField()   # 1-10
#     text = models.TextField()
#     created_at = models.DateTimeField(auto_created=True)
#
#     class Meta:
#         unique_together = ['user', 'movie']  # один отзыв на фильм
#
#     def __str__(self):
#         return f'{self.user} - {self.movie} - {self.rating}/10'
#
# # Create your models here.
