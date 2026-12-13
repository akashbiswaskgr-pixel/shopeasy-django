from products.models import Product


def generate_sku(product: Product) -> str:
  """
    Generate SKU for a product

    `SE-[ABCD]-[DDMMYY]-[XXXX]`
    """
  cat = product.category.name.strip().upper()
  date = product.created_at.strftime("%d%m%y")
  padded_pk = str(product.pk).zfill(4)

  return f"SE-{cat[:2] + cat[-2:]}-{date}-{padded_pk}"
