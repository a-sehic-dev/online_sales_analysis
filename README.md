# Online Sales Analysis

Python projekat za analizu prodaje u online prodavnici, razvijen kroz OOP koncepte i Git verzionisanje.

## Klase

### Product (product.py)
Proizvod sa atributima `name`, `price` i `quantity`.
- `display_info()` - prikaz podataka o proizvodu
- `update_quantity(new_quantity)` - ažuriranje količine

### ProductManager (product_manager.py)
Upravlja listom proizvoda.
- `add_product(product)` - dodavanje proizvoda
- `remove_product(name)` - uklanjanje proizvoda po imenu
- `display_products()` - prikaz svih proizvoda
- `total_inventory_value()` - ukupna vrednost inventara

### Cart (cart.py)
Korpa kupca.
- `add_to_cart(product)` - dodavanje proizvoda u korpu
- `total_cart_value()` - ukupna vrednost korpe (iznos za naplatu)
- `display_cart()` - prikaz sadržaja korpe

## Pokretanje

```
python main.py
```

## Napomena
Datoteka `config.json` (poverljivi podaci) i snimci ekrana se ne verzionišu (vidi `.gitignore`).
