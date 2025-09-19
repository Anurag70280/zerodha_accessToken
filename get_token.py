from kiteconnect import KiteConnect

api_key = "qpiqd07vg97azj0j"
api_secret = "c4yn5p9b4lq6cpz908jps6neu58i4x0l"
request_token="QTwUBl0kZ9duJdimKCiqTl0Nfw4SVNc7"

kite = KiteConnect(api_key=api_key)

try:
    # Generate access token
    data = kite.generate_session(request_token, api_secret=api_secret)
    access_token = data["access_token"]
    
    print(" Access Token:", access_token)

    # Optionally set it in Kite client
    kite.set_access_token(access_token)

except Exception as e:
    print("Error generating access token:", e)


#https://kite.zerodha.com/connect/login?api_key=qpiqd07vg97azj0j&v=3