orders = [
    {
        "customer": "Ahmet",
        "items": ["Laptop", "Mouse", "Mouse"],
        "total": 18500,
        "is_paid": True
    },
    {
        "customer": "Zeynep",
        "items": ["Keyboard"],
        "total": 2500,
        "is_paid": False
    },
    {
        "customer": "Mehmet",
        "items": ["Monitor", "HDMI Cable", "Monitor"],
        "total": 7200,
        "is_paid": True
    },
    {
        "customer": "Mehmet",
        "items": ["Monitor", "HDMI Cable", "Monitor"],
        "total": 7200,
        "is_paid": True
    }
]
print(f"################ Sipariş Analizi ################")
print()


#########  1-Sipariş Sayısı Analizi

# - Toplam sipariş sayısı
total_orders=len(orders)

# - Ödenmiş sipariş sayısı ve Ödenmemiş sipariş sayısı
total_paid_orders=0
total_not_paid_orders=0

if orders[0]['is_paid']:
    total_paid_orders+=1
else:
    total_not_paid_orders+=1

if orders[1]['is_paid']:
    total_paid_orders+=1
else:
    total_not_paid_orders+=1

if orders[2]['is_paid']:
    total_paid_orders+=1
else:
    total_not_paid_orders+=1

if orders[3]['is_paid']:
    total_paid_orders+=1
else:
    total_not_paid_orders+=1

# 1 - Sipariş Sayısı Analizi Çıktısı
print(f"total orders:",{total_orders})
print(f"total paid orders:",{total_paid_orders})
print(f"total not paid orders:",{total_not_paid_orders})
print()
print()
print()

# ------------------------------------------------------------------------------------------------------------
print(f"################ Müşteri Analizi ################")
print()


######### 2-Müşteri Listesi

# Tüm müşteri isimlerini bir liste haline getir
customer_list=[]
customer_list.append(orders[0]['customer'])
customer_list.append(orders[1]['customer'])
customer_list.append(orders[2]['customer'])
customer_list.append(orders[3]['customer'])

# Tekrar eden müşteri varsa set kullanarak temizle
customer_set=set(customer_list)

# 2-Müşteri Listesi Çıktısı
print(f"Customers (list):",customer_list)
print(f"Customers (set):",customer_set)
print()
print()
print()

# ------------------------------------------------------------------------------------------------------------
print(f"################ Ürün Analizi ################")
print()

######## 3- Ürün Analizi

# - Tüm siparişlerde geçen ürünleri bir listeye topla
items_list=[]
items_list=orders[0]['items']+orders[1]['items']+orders[2]['items']+orders[3]['items']

# - Aynı ürünlerin tekrar ettiğini göster

# - Unique ürünleri **set** ile ayır
unique_items=set(items_list)

print(f"items list:",items_list)
print(f"unique items:",unique_items)

print()
print()
print()

# ------------------------------------------------------------------------------------------------------------
print(f"################ Sipariş Durumu Kontrolü ################")
print()

# - Eğer ödeme yapılmışsa:
    
#     ```
#     "Sipariş onaylandı"
    
#     ```
    
# - Eğer ödeme yapılmamışsa:
    
#     ```
#     "Ödeme bekleniyor"
    
#     ```


# Çıktı:
if orders[0]['is_paid']:
    print("Sipariş 1 onaylandı")
else:
    print("Sipariş 1 için Ödeme bekleniyor")

if orders[1]['is_paid']:
    print("Sipariş 2 onaylandı")
else:
    print("Sipariş 2 için Ödeme bekleniyor")

if orders[2]['is_paid']:
    print("Sipariş 3 onaylandı")
else:
    print("Sipariş 3 için Ödeme bekleniyor")

if orders[3]['is_paid']:
    print("Sipariş 4 onaylandı")
else:
    print("Sipariş 4 için Ödeme bekleniyor")

print()
print()
print()

# ------------------------------------------------------------------------------------------------------------
print(f"################ Güvenli Sipariş Özeti (Tuple) ################")
print()

# Her sipariş - `(müşteri_adı, toplam_tutar)` şeklinde tutulmalı

###Tuple değiştirilemez çünkü immutabledır. ##

orders_tuple=tuple()
orders_tuple=[(orders[0]['customer'],orders[0]['total']),(orders[1]['customer'],orders[1]['total']),(orders[2]['customer'],orders[2]['total']),(orders[3]['customer'],orders[3]['total'])]

# Çıktı
print(f"Security Order Summary:",set(orders_tuple))

