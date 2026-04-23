# ✅ Guide Subscription Plans Implementation - COMPLETE

## Overview
The guide registration payment system has been converted from a one-time fee to a subscription-based model with 3 tiers.

## Subscription Plans

### 1. **Basic Plan** - ₹99/month 🌟
- Basic listing
- Up to 5 places
- Email support

### 2. **Pro Plan** - ₹299/month ⭐ (Popular)
- Premium listing
- Up to 20 places
- Priority support
- Basic analytics

### 3. **Pro Max Plan** - ₹599/month 🚀
- Featured listing
- Unlimited places
- 24/7 support
- Advanced analytics
- Full marketing tools

---

## Files Modified/Created

### Models (`guide/models.py`)
✅ Updated `Payment` model with:
- `plan` field (choices: basic, pro, pro_max)
- `billing_cycle` field (monthly/yearly)
- `PLAN_CHOICES` and `PLAN_AMOUNTS` constants
- Updated `__str__` method to display plan info

✅ Added `PLAN_AMOUNTS` dictionary for pricing:
```python
PLAN_AMOUNTS = {
    'basic': 99.99,
    'pro': 299.99,
    'pro_max': 599.99,
}
```

### Views (`guide/views.py`)
✅ New `guide_choose_plan()` view:
- Displays all 3 plans with features
- Retrieves selected plan from POST
- Stores plan in session
- Redirects to payment page

✅ Updated `guide_payment()` view:
- Gets selected plan from session
- Calculates amount based on plan
- Creates Payment record with plan info
- Passes plan details to template

✅ Updated `guide_registration()` view:
- Redirects to `guide_choose_plan` instead of `guide_payment`

### Templates

#### `guide/templates/guide_choose_plan.html` (NEW)
✅ Created plan selection page with:
- 3 card-based plan displays
- Feature lists for each plan
- Visual indicators (Popular badge for Pro)
- Responsive design
- Smooth hover effects
- Plan selection form

#### `guide/templates/guide_payment.html` (UPDATED)
✅ Enhanced payment page with:
- Plan information display
- Plan-specific badge colors
- Subscription feature list
- Plan-based button colors
- Dynamic amount display
- "Change Plan" button

### URLs (`guide/urls.py`)
✅ Added routes:
- `path('choose-plan/', views.guide_choose_plan, name='guide_choose_plan')`

### Migrations (`guide/migrations/0002_guide_is_paid_payment.py`)
✅ Updated migration with:
- `plan` field with PLAN_CHOICES
- `billing_cycle` field with choices
- Updated Payment model schema

---

## User Flow

```
1. Guide Registration (guide_register.html)
   ↓
2. Choose Plan (guide_choose_plan.html)
   ↓
3. Payment Page (guide_payment.html)
   ├─ Display selected plan
   ├─ Show plan features
   ├─ Show plan price
   └─ Accept payment
   ↓
4. Payment Success (redirect to guide_dashboard)
```

---

## How It Works

### Registration Flow
1. Guide registers via `guide_registration` form
2. Guide data is saved to database
3. Session stores `guide_id` and `is_login=True`
4. Redirects to **Plan Selection Page**

### Plan Selection
1. Display 3 subscription plans
2. User selects a plan
3. Selected plan stored in session (`session['selected_plan']`)
4. Redirects to payment page

### Payment Processing
1. Payment view retrieves selected plan from session
2. Calculates amount based on plan (₹99, ₹299, or ₹599)
3. Creates Payment record with plan info
4. Template displays plan-specific payment details
5. User pays
6. On success:
   - Payment record updated
   - `Guide.is_paid = True` (saved)
   - Redirect to dashboard

---

## Testing Steps

1. **Run migration:**
   ```bash
   python manage.py migrate
   ```

2. **Test Guide Registration:**
   - Go to `/guide/registration/`
   - Fill in all fields
   - Click Submit

3. **Test Plan Selection:**
   - Should be redirected to plan choice page
   - See 3 plans with features
   - Click "Choose Plan" button

4. **Test Payment:**
   - Should be redirected to payment page
   - See selected plan details
   - See plan-specific price (₹99, ₹299, or ₹599)
   - Click "Change Plan" to go back and select different plan
   - Fill payment form with test card
   - Submit payment

5. **Verify Database:**
   - Check `guide_payment` table for:
     - plan field value
     - Correct amount for selected plan
     - Status = 'success'

---

## Database Schema

### Payment Table - New Fields
```sql
ALTER TABLE guide_payment ADD COLUMN plan VARCHAR(20) DEFAULT 'basic';
ALTER TABLE guide_payment ADD COLUMN billing_cycle VARCHAR(20) DEFAULT 'monthly';
```

---

## Key Files Summary

| File | Change | Lines |
|------|--------|-------|
| `guide/models.py` | Updated Payment model | +25 |
| `guide/views.py` | Added plan selection, updated payment | +70 |
| `guide/urls.py` | Added plan selection route | +1 |
| `guide/templates/guide_choose_plan.html` | New template | ~200 |
| `guide/templates/guide_payment.html` | Enhanced template | +50 |
| `guide/migrations/0002_guide_is_paid_payment.py` | Updated migration | +7 |

---

## Features Implemented

✅ 3-tier subscription model
✅ Plan selection page
✅ Dynamic pricing based on plan
✅ Plan features display
✅ Visual plan differentiation
✅ Change plan option
✅ Payment record with plan info
✅ Session-based plan management
✅ Responsive design
✅ Database migration ready

---

## Next Steps

1. Run `python manage.py migrate` to apply schema changes
2. Test the complete registration → plan → payment flow
3. Verify plans are saved correctly in Payment table
4. Consider adding:
   - Plan upgrade/downgrade logic
   - Recurring payment setup
   - Invoice generation
   - Usage limits per plan (if needed)

