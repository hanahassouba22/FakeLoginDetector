def check_fake_login(url):
    bad_signs = ['free', 'login', 'verify', 'account', 'secure', 'update']
    suspicious = sum(1 for sign in bad_signs if sign in url.lower())
    
    if suspicious >= 2:
        return "🚨 FAKE LOGIN PAGE! Too many red flags."
    elif 'http' not in url or 'randomdomain' in url:
        return "⚠️  SUSPICIOUS URL!"
    else:
        return "✅ Looks safe!"

# Test it
urls = [
    "https://bank.com/login",
    "https://freelogin-secure.com/verify-account",
    "https://google.com"
]

for url in urls:
    print(f"{url}\n{check_fake_login(url)}\n")
