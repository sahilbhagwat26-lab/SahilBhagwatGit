# 🧪 TESTING RAZORPAY PAYMENT - STEP BY STEP

## ❓ Quick Answer

**NO** - You **don't need** to create agent/customer accounts first.  
**NO** - You **don't need** environment variables for TEST mode.  
**Just go directly to hotel registration** and test the payment flow.

---

## 📋 COMPLETE TESTING PATH

### **Step 1: Start The Server**
```bash
cd d:\Travel-Guide-AI\Travel-Guide-AI
python manage.py runserver
```

**Output should show:**
```
Starting development server at http://127.0.0.1:8000/
```

✅ **Server is running**

---

### **Step 2: Go To Hotel Registration (Direct URL)**
```
http://127.0.0.1:8000/accommodation/registration/
```

**You should see:**
- Hotel Owner Name field
- Owner Email field
- Owner Phone field
- Password field
- Hotel Name field
- Hotel Email field
- Hotel Phone field
- Hotel Address field
- Country, State, City, Place dropdowns
- Opening/Closing times
- Rating field
- etc.

✅ **Registration form loaded**

---

### **Step 3: Fill The Registration Form**

Use these dummy values (ALL FIELDS REQUIRED):

```
SECTION 1: Hotel Owner Details
- Hotel Owner Name: John Doe
- Owner Email: owner@example.com
- Owner Phone: 9876543210
- Password: TestPass123!
- Confirm Password: TestPass123!

SECTION 2: Hotel Details
- Hotel Name: Test Hotel XYZ
- Hotel Email: hotel@example.com
- Hotel Phone: 9123456789
- Hotel Address: 123 Main Street, Downtown
- Location on Map: https://maps.google.com (any URL)
- Description: Test hotel for payment (optional)

SECTION 3: Location
- Country: India (select from dropdown)
- State: Maharashtra (select from dropdown)
- City: Mumbai (select from dropdown)
- Place: Marine Drive (select from dropdown)

SECTION 4: Operating Hours
- Weekday Opening Time: 09:00
- Weekday Closing Time: 23:00
- Weekend Opening Time: 08:00
- Weekend Closing Time: 00:00
- Weekly Closed On: Monday (select from dropdown)

SECTION 5: Rating
- Rating: 8.5
```

✅ **Form filled completely**

---

### **Step 4: Submit Registration Form**

Click **"Register"** button

**What happens:**
```
1. Form validates all fields
2. Hotel record created in database (is_paid = False)
3. Session created with hotel_owner_id
4. Confirmation email attempt (may show error, that's OK)
5. AUTO-REDIRECTS to payment page
```

✅ **Auto-redirected to:** `http://127.0.0.1:8000/accommodation/payment/`

---

### **Step 5: Payment Page Appears**

**You should see:**
- Hotel name displayed
- Email displayed
- Amount: **₹99.99**
- Green button: **"Proceed to Payment"**
- Accepted payment methods listed
- Safety badge

✅ **Payment page loaded**

---

### **Step 6: Click "Proceed to Payment"**

**Button behavior:**
- Button becomes disabled
- Button shows spinner
- Razorpay popup **opens automatically**

✅ **Razorpay popup opened**

---

### **Step 7: Enter Test Card Details**

**In the Razorpay popup, fill:**

```
Card Number: 4111111111111111
Expiry: 12/25 (or any future date)
CVV: 123 (any 3 digits)
Cardholder Name: Test User (any name)
```

⚠️ **NO OTP needed in TEST mode**  
(Sometimes it asks, just enter 123456)

✅ **Test card entered**

---

### **Step 8: Click "Pay Now"**

**Instant TEST mode response:**
```
✅ Payment processes INSTANTLY (no bank wait)
✅ Razorpay returns success signal
✅ JavaScript handler captures payment data
✅ Backend verifies signature
✅ Database updates:
   - Payment.status = 'success'
   - Hotel.is_paid = True
✅ AUTO-REDIRECTS to dashboard
```

✅ **Redirected to:** `http://127.0.0.1:8000/accommodation/dashboard/`

---

### **Step 9: Verify In Dashboard**

**You should see:**
- Hotel details form
- Upload images section
- Add rooms section
- Hotel data management panel

✅ **Dashboard accessible = Payment worked!**

---

## 🔍 VERIFY IN DATABASE

```bash
# Open Django shell
python manage.py shell

# Check hotel was created
>>> from accommodation.models import Hotel, Payment
>>> hotel = Hotel.objects.last()
>>> hotel.hotel_name
'Test Hotel XYZ'
>>> hotel.is_paid
True  # ✅ Should be True after payment

# Check payment record
>>> payment = Payment.objects.get(hotel=hotel)
>>> payment.status
'success'
>>> payment.razorpay_payment_id
'pay_XXXXX...'  # Will have payment ID

# Exit
>>> exit()
```

---

## ✅ WHAT YOU SHOULD SEE (Success Flow)

```
Registration Form
       ↓
       ↓ (Submit)
       ↓
Payment Page
       ↓
       ↓ (Click "Proceed to Payment")
       ↓
Razorpay Popup Opens
       ↓
       ↓ (Enter card: 4111111111111111)
       ↓
       ↓ (Click Pay Now)
       ↓
✅ SUCCESS MESSAGE
       ↓
       ↓ (Redirect)
       ↓
Dashboard Page
       ↓ (Hotel details shown)
       ↓
✅ PAYMENT COMPLETE
```

---

## ❌ COMMON ERRORS & FIX

### Error 1: "Page not found" at /accommodation/registration/
**Fix:**
```bash
# Make sure migrations are applied
python manage.py migrate accommodation
```

### Error 2: "RAZORPAY_KEY_ID not defined"
**Fix:**
```bash
# Check settings.py has these lines at bottom
RAZORPAY_KEY_ID = 'rzp_test_1DP5MMOk78jBBJ'
RAZORPAY_KEY_SECRET = 'UtJt5pV0TCc3aBqxAZbqwLdp'

# If missing, add them to travelling/settings.py
```

### Error 3: Razorpay popup doesn't open
**Fix:**
- Check browser console (F12) for JavaScript errors
- Clear browser cache (Ctrl+Shift+Del)
- Try different browser
- Check KEY_ID starts with `rzp_test_`

### Error 4: "Payment failed" after entering card
**Fix:**
- Use exactly: `4111111111111111`
- Not: `4111-1111-1111-1111` (no dashes)
- Not: other numbers

### Error 5: Button stays disabled after popup closes
**Fix:**
- Refresh page (F5)
- Try again
- This is just UI, payment wasn't processed

### Error 6: Can't fill dropdowns (Country/State/City)
**Fix:**
```bash
# Database might be empty, load dummy data
python manage.py shell

>>> from travelling.filter_data.get_data import get_countries
>>> countries = get_countries()
>>> print(countries[:5])
['India', 'USA', ...]  # Should show options
```

If empty, you need to populate the Place table first - ask me for data import script.

---

## 📊 WHAT HAPPENS AT EACH STEP

### Registration Form Submission
```python
# accommodation/views.py - hotel_owner_registration()
✓ Validates form
✓ Checks password match
✓ Creates Hotel in database (is_paid=False)
✓ Sets session['hotel_owner_id'] = hotel_id
✓ Sends confirmation email
✓ Redirects to 'hotel_payment' URL
```

### Payment Page Load
```python
# accommodation/views.py - hotel_payment()
✓ Checks session exists
✓ Gets Hotel from database
✓ Creates Razorpay client
✓ Calls client.order.create() → Gets order_id
✓ Saves Payment record (status='pending')
✓ Renders hotel_payment.html with order_id
```

### Razorpay Verification
```python
# accommodation/views.py - hotel_payment_success()
✓ Receives JSON from frontend
✓ Gets order_id, payment_id, signature
✓ Creates Razorpay client
✓ Calls client.utility.verify_payment_signature()
✓ If valid: Updates Payment & Hotel records
✓ Returns JSON with redirect URL
```

### Dashboard Access
```python
# accommodation/views.py - hotel_dashboard()
✓ Checks session['hotel_owner_id']
✓ Gets Hotel from database
✓ Checks if hotel.is_paid == True
✓ If False: Redirects back to /payment/
✓ If True: Renders dashboard template
```

---

## 🚀 QUICK TEST (2 MINUTES)

**Just do this:**

```bash
# 1. Terminal
cd d:\Travel-Guide-AI\Travel-Guide-AI
python manage.py runserver

# 2. Browser
http://127.0.0.1:8000/accommodation/registration/

# 3. Fill form with values from "Step 3" above
# 4. Click Register
# 5. Payment page appears
# 6. Click "Proceed to Payment"
# 7. Enter card: 4111111111111111
# 8. Click Pay Now
# 9. Dashboard appears ✅
```

---

## 📱 NO ENVIRONMENT VARIABLES NEEDED FOR TEST

**TEST mode works with hardcoded TEST keys in settings.py:**
```python
# Already in settings.py - NO need to add .env
RAZORPAY_KEY_ID = 'rzp_test_1DP5MMOk78jBBJ'
RAZORPAY_KEY_SECRET = 'UtJt5pV0TCc3aBqxAZbqwLdp'
```

**For PRODUCTION only:** Use environment variables
```python
import os
RAZORPAY_KEY_ID = os.environ.get('RAZORPAY_KEY_ID')
RAZORPAY_KEY_SECRET = os.environ.get('RAZORPAY_KEY_SECRET')
```

---

## 🎯 TESTING MATRIX

| Test Case | Expected Result | Status |
|-----------|---|---|
| Fill registration form | Form accepts all data | Test Step 3 |
| Submit registration | Hotel created, redirected to payment | Test Step 4 |
| Payment page loads | Razorpay checkout button displayed | Test Step 5 |
| Click payment button | Razorpay popup opens | Test Step 6 |
| Enter test card | Card accepted, can click Pay | Test Step 7-8 |
| Payment processes | Success, redirects to dashboard | Test Step 8-9 |
| Access dashboard | Dashboard loads without redirect | Test Step 9 |
| Reload payment page | Redirects to dashboard (already paid) | Manual test |
| Try dashboard without paying | Redirects to payment page | Manual test |
| Check database | Payment record exists with status='success' | Test Step "Verify in Database" |

---

## 💾 DO NOT NEED TO CREATE

❌ Customer account  
❌ Agent account  
❌ Admin account  
❌ Environment file (.env)  
❌ Additional database tables  
❌ Configuration files  

**Everything is ready to use!**

---

## ✅ CHECKLIST BEFORE TESTING

- [x] Django server installed
- [x] razorpay package installed (`pip install razorpay`)
- [x] Migrations applied (`python manage.py migrate accommodation`)
- [x] RAZORPAY_KEY in settings.py
- [x] hotel_payment.html template exists
- [x] URLs configured in urls.py
- [x] Views defined in views.py
- [x] Models updated (is_paid, Payment)

**All done! Ready to test.**

---

## 🆘 IF STILL STUCK

Run this diagnostic:

```bash
# Terminal 1: Start server
cd d:\Travel-Guide-AI\Travel-Guide-AI
python manage.py runserver

# Terminal 2: Check everything
python manage.py shell

>>> from django.conf import settings
>>> print("KEY_ID:", settings.RAZORPAY_KEY_ID[:15])
>>> print("SECRET:", settings.RAZORPAY_KEY_SECRET[:10])

>>> from accommodation.models import Hotel, Payment
>>> print("Models loaded ✓")

>>> from accommodation.views import hotel_payment
>>> print("Views loaded ✓")

>>> exit()

# Browser:
# http://127.0.0.1:8000/accommodation/registration/
```

If all ✓, you're ready!

---

## 📞 SUMMARY

**You DO NOT need:**
- Agent account
- Customer account  
- Setup environment variables
- Additional configuration

**You JUST need to:**
1. Start Django server
2. Go to registration URL
3. Fill hotel owner form
4. Payment page appears automatically
5. Use test card: 4111111111111111
6. Dashboard loads after payment

**That's it!** The entire flow is automated.

---

**Let me know if you hit any specific error!** Share the exact error message and I'll fix it.
