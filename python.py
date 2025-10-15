import requests
from bs4 import BeautifulSoup

def get_account_details(username):
    url = f"https://example-site.com/profile/{username}"
    
    # Send GET request to the profile page
    response = requests.get(url)
    
    # Parse HTML content using BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Extract all important account details including password field
    email = soup.select_one('.profile-email')
    email = email.text.strip() if email else "Private or not visible"
    
    phone = soup.select_one('.profile-phone')
    phone = phone.text.strip() if phone else "Private or not visible"
    
    # Handle password field specifically since we know it exists differently
    password_field = soup.select_one('#password-field')  
    password_exists = bool(password_field)
    
    # Return structured results
    return {
        'Username': username,
        'Email': email,
        'Phone': phone,
        'Has Password Field': password_exists,
        'URL': url
    }

# Testing
results = get_account_details('nirapandya_0904_')
for k, v in results.items():
    print(f"{k}: {v}")
