from django.db import models

# Create your models here.
class category (models.Model):
    name = models.CharField(max_length=120)
    img = models.ImageField(upload_to='media/')
  
    
    def __str__(self):
       return self.name 

class NewProducts (models.Model):
    category = models.ForeignKey(category,on_delete=models.CASCADE,default='0')
    name = models.CharField(max_length=120) 
    img = models.ImageField(upload_to='media/')
    price = models.IntegerField()
    old_price = models.IntegerField()
    new = models.BooleanField(default=False)
    discount = models.IntegerField(default=0)

    def get_discount_price(self):
        return self.price - (self.price * self.discount // 100)

    def __str__(self):
        return self.name 
    
class newwproduct(models.Model):
    category = models.ForeignKey(category,on_delete=models.CASCADE,default='0')
    name = models.CharField(max_length=120) 
    img = models.ImageField(upload_to='media/')
    price = models.IntegerField()
    old_price = models.IntegerField()
    new = models.BooleanField(default=False)
    discount = models.IntegerField(default=0)

    def get_discount_price(self):
        return self.price - (self.price * self.discount // 100)

    def __str__(self):
        return self.name 

class store(models.Model):
        category = models.ForeignKey(category,on_delete=models.CASCADE,default='0')
        name = models.CharField(max_length=120) 
       


        def __str__(self):
                return self.name 


class brand (models.Model):
        category = models.ForeignKey(category,on_delete=models.CASCADE,default='0')
        name = models.CharField(max_length=120) 
 

        def __str__(self):
                return self.name 

class store3 (models.Model):
        category = models.ForeignKey(category,on_delete=models.CASCADE,default='0')
        name = models.CharField(max_length=120) 
        img = models.ImageField(upload_to='media/')
        price = models.IntegerField()
        old_price = models.IntegerField()
        new = models.BooleanField(default=False)
        discount = models.IntegerField(default=0)

        def get_discount_price(self):
            return self.price - (self.price * self.discount // 100)

        def __str__(self):
                return self.name 


class Checkout(models.Model):
      fname = models.CharField(max_length=120)
      lname= models.CharField(max_length=120)
      email = models.EmailField()
      adress = models.CharField(max_length=200)
      city = models.CharField(max_length=120)
      country = models.CharField(max_length=120)
      zip_Code = models.IntegerField()
      phone_Number = models.IntegerField()
      order_notes = models.TextField()




class blank(models.Model):
    fname =models.CharField(max_length=120)
    lname = models.CharField(max_length=120)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
   

    