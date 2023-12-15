from django.db import models

# Create your models here.

class Livres(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=200)
    description = models.CharField(max_length=400)
    
    def __str__(self):
        return self.titre

class Commentaires(models.Model):
    nombreCommentaire = models.IntegerField()
    livre = models.ForeignKey(Livres,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.livre , self.nombreCommentaire
    
class Notes(models.Model):
    note = models.CharField(max_length=15)
    livre = models.ForeignKey(Livres,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.note ,self.livre
    
