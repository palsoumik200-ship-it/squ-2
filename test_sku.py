from sku_generator import generate_sku

VALID = [
    ("Laptop", "Electronics", "Not Applicable", "ELE-LAP-NA"),
    ("headphones", "Electronics", "Not Applicable", "ELE-HEA-NA"),
    ("  smart watch ", "ELECTRONICS", "Small", "ELE-SMA-S"),
    ("4K Monitor", "Electronics", "Large", "ELE-4KM-L"),
    ("T-Shirt", "Clothing", "Medium", "CLO-TSH-M"),
    ("Jeans", "Clothing", "Large", "CLO-JEA-L"),
    ("Hoodie", "clothing", "extra large", "CLO-HOO-XL"),
    ("Socks", "Clothing", "Small", "CLO-SOC-S"),
    ("Basmati Rice", "Food", "Large", "FOO-BAS-L"),
    ("Tea", "Food", "Small", "FOO-TEA-S"),
    ("Jam", "Food", "Medium", "FOO-JAM-M"),
    ("Ox", "Food", "Not Applicable", "FOO-OXX-NA"),
    ("Belt", "Accessories", "Medium", "ACC-BEL-M"),
    ("Cap", "Accessories", "Extra Large", "ACC-CAP-XL"),
    ("Wallet", "Accessories", "Not Applicable", "ACC-WAL-NA"),
    ("Sun-glasses", "Accessories", "Not Applicable", "ACC-SUN-NA"),
]
INVALID = [
    ("", "Food", "Small"), ("   ", "Clothing", "Large"),
    ("@#$%", "Electronics", "Small"), ("---", "Accessories", "Medium"),
    ("Chair", "Furniture", "Large"), ("Pen", "", "Small"),
    ("Shirt", "Clothing", "XXL"), ("Milk", "Food", ""),
]


def accepted(args):
    try:
        generate_sku(*args)
        return True
    except ValueError:
        return False


if __name__ == "__main__":
    tp = sum(accepted(c[:3]) for c in VALID)
    fp = sum(accepted(c) for c in INVALID)
    fn, tn = len(VALID) - tp, len(INVALID) - fp
    exact = sum(generate_sku(*c[:3]) == c[3] for c in VALID)
    print(f"TP={tp} TN={tn} FP={fp} FN={fn} exact={exact}/{len(VALID)}")
