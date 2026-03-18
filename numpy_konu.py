import numpy as np


# python list
# my_list= [1,2,3,4,5,6,7]

# numpy list

# np_my_list= np.array([1,2,3,4,5,6,7,8,9])

# print(type(my_list))
# print(type(np_my_list))

# Multi dimensional liste-array oluşturma

# py_multi=[[1,2,3],[4,5,6],[7,8,9]]
# np_multi=np_my_list.reshape(3,3)

# print(py_multi)
# print(np_multi)

# Dizilerin boyutunu öğrenme (ndim komutu)

# print(np_my_list.ndim) #(1 boyutlu)
# print(np_multi.ndim) #(2 boyutlu (3,3))


# Matrislerin kaça kaç olduğunu öğrenme (shape)

# print(np_my_list.shape)
# print(np_multi.shape)

# Array oluştururken tek tek hepsini yazmak istemezsek arange() kullanırız başlangıç dahil bitiş dahil değil.

# result=np.arange(1,5) # 1 dahil 5 dahil değil
# result1=np.arange(10,100,5) # 5 artış miktarı
# print(result1)


# 0'lardan oluşan bir dizi oluşturmak için 1'lerden oluşması için ones

# result=np.zeros(10) # 10 tane 0
# result1=np.ones(10)
# print(result1)


# Belirli bir aralığı istediğimiz parçalara bölmek için linspace() kullanılır

# result= np.linspace(0,1000,5) #0'dan başla 1000 dahil 5 eşit parçaya böl

# print(result)

# Belirli bir aralıkta tam sayı üretme random.randint

# result= np.random.randint(0,50,5)
# print(result)

# result=np.random.rand(3) # 0 ile 1 arasında sayı üretir paranteze kaç tane üreteceğini yaz eğer randn yaparsan negatif de üretir
# result1=np.random.randn(3)
# print(result)
# print(result1)

# np_multi=np.arange(50)
# np_multi=np_multi.reshape(5,10)
# np_sum_row=np_multi.sum(axis=1) # satırlar toplamı
# np_sum_column=np_multi.sum(axis=0) # sütunlar toplamı

# print("Sum of rows= ", np_sum_row)
# print("Sum of columns= ", np_sum_column)

# np_nmbrs= np.random.randint(1,100,10)
# print(np_nmbrs)
# max=np_nmbrs.max() #    array'deki max number'ı verir
# min=np_nmbrs.min() #    array'deki min number'ı verir
# average=np_nmbrs.mean() #   array'in ortalamasını verir
# index=np_nmbrs.argmax() #   array'deki max number'ın index'ini verir
# index1=np_nmbrs.argmin() #   array'deki min number'ın index'ini verir
# print(max,min,average,index,index1)

# Eğer bir array'in referansını yani adresini kopyalarsak her iki kopyada da değişiklik olur ama copy() kullanırsak 
# farklı adreslerde aynı diziler olur ve farklı adres olduğu için ayrı ayrı değişiklik yapabiliriz.

# arr1=np.arange(1,10)
# arr2=arr1 #Aynı adresi gösteren 2 değişken bu yüzden değişiklik her iki değişkende de olur
# arr1[0]=20 # bunu yaparsam arr2 de değişir.

# arr3=arr2.copy()
# arr3[1]=30 # böyle yaparsam sadece arr3 değişir 2 etkilenmez


# ARRAY OPERATIONS


# arr1=np.random.randint(1,100,6)
# arr2=np.random.randint(1,100,6)
# print(arr1)
# print(arr2)

# print(arr1+arr2)
# print(arr1+10)
# print(arr1-arr2)
# print(arr1/arr2)
# print(arr1*arr2)
# print(arr1*10)
# print(np.sin(arr1))
# print(np.cos(arr2))
# print(np.sqrt(arr2))
# print(np.log(arr1))

# result=np.vstack((arr1,arr2))
# result1=np.hstack((arr1,arr2))

# print(result)
# print(result1)

# test=result>= 5

# print(test)
