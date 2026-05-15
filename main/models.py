from django.db import models

# Create your models here.
class AboutHeder(models.Model):
    name=models.CharField(max_length=100)
    title=models.CharField(max_length=100)
    img=models.ImageField(upload_to='media/')

    def __str__(self):
        return self.name

class AboutHeder2(models.Model):
    name1=models.CharField(max_length=100)
    name2=models.CharField(max_length=100)
    name3=models.CharField(max_length=100)
    name4=models.CharField(max_length=100)
    name5=models.CharField(max_length=100)
    name6=models.CharField(max_length=100)
    name7=models.CharField(max_length=100)
    name8=models.CharField(max_length=100)
    name9=models.CharField(max_length=100)
    name10=models.CharField(max_length=100)
    name11=models.CharField(max_length=100)
    title=models.CharField(max_length=100)
    img=models.ImageField(upload_to='media/')
    img=models.ImageField(upload_to='media/')
    img=models.ImageField(upload_to='media/')




class Lagis(models.Model):
    img=models.ImageField(upload_to='media')
    name=models.CharField(max_length=100)
    text=models.TextField()
    batafsil=models.CharField(max_length=100)

    def __str__(self):
        return self.name



class Lagis2(models.Model):
    img=models.ImageField(upload_to='media')
    name=models.CharField(max_length=100)
    text=models.TextField()
    batafsil=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class AboutHeder5(models.Model):
    img=models.ImageField(upload_to='media')
    name10=models.CharField(max_length=100)
    name20=models.CharField(max_length=100)    
    def __str__(self):
        return self.name10
    
class aboutheder6(models.Model):
    img=models.ImageField(upload_to='media')
    name03=models.CharField(max_length=100)
    name40=models.CharField(max_length=100)
    name50=models.CharField(max_length=100)
    name06=models.CharField(max_length=100)
    name70=models.CharField(max_length=100)
    name89=models.CharField(max_length=100)
    batafsil=models.CharField(max_length=100)    
    def __str__(self):
        return self.name03
    
class aboutheder7(models.Model):
    img=models.ImageField(upload_to='media')
    name0=models.CharField(max_length=100)
    name770=models.CharField(max_length=100)
    name99=models.TextField(max_length=100)
    name909=models.TextField(max_length=100)
    batafsil=models.CharField(max_length=100)    
    def __str__(self):
        return self.name0
class kok (models.Model):
   name22=models.CharField(max_length=100)
   name77=models.ImageField(upload_to='media')
   name66=models.ImageField(upload_to='media')
   name33=models.ImageField(upload_to='media')
   name11=models.ImageField(upload_to='media')

   def __str__(self):
        return self.name22
class kok2 (models.Model):
   name222=models.CharField(max_length=100)
   name223=models.CharField(max_length=100)

   def __str__(self):
        return self.name222
   
class kok3 (models.Model):
   name227=models.ImageField(upload_to='media/')
   name226=models.TextField()
   name224=models.CharField(max_length=100)


   def __str__ (self):
        return self.name226

class kok4 (models.Model):
   name897=models.TextField()
   name456=models.CharField(max_length=100)
   name67=models.TextField()
   name450=models.CharField(max_length=100)
   name458=models.CharField(max_length=100)
   name451=models.CharField(max_length=100)

def __str__ (self):
     return self.name897

class kok5 (models.Model):
   name111=models.CharField(max_length=100)
   name667=models.EmailField()
   name767=models.IntegerField()

def __str__ (self):
     return self.name111

class kok6 (models.Model):
   name1111=models.ImageField(upload_to='media/')
   name66677=models.CharField(max_length=100)

def __str__ (self):
     return self.name1111

class kok7 (models.Model):
   name11111=models.CharField(max_length=100)
   name666777=models.CharField(max_length=100)

   def __str__(self):
        return self.name11111
   

class kok8 (models.Model): 
   name111111=models.ImageField(upload_to='media/')
   name6667777=models.CharField(max_length=100)
   name66677777=models.TextField()


