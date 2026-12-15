===== FILE: error_codes.md =====
ShopEase System Error Codes and Troubleshooting Guide
Last updated: December 13, 2026

This document explains common ShopEase application, authentication, shipping, and payment error codes.

Each error code has a distinct meaning and resolution procedure. Customers and support agents should use the exact code displayed on the application rather than assuming that similar-looking codes indicate the same problem.
ERR-4021
Meaning
ERR-4021 indicates that the requested product is temporarily unavailable in the selected warehouse.

The product may still appear in search results, but inventory cannot be reserved for the order.
Common Causes
- The last available unit was purchased by another customer.
- Warehouse inventory synchronization is delayed.
- The selected delivery location is not supported by the available warehouse.
- Inventory was temporarily removed for quality inspection.
How to Fix
1. Refresh the product page.
2. Check availability using the delivery PIN code.
3. Try again after 30 minutes.
4. Select another available product variant if necessary.
Contact the Inventory Support Team if the error continues for more than 2 hours.
ERR-4022
Meaning
ERR-4022 indicates that the product variant selected by the customer does not match the available inventory configuration.

Unlike ERR-4021, this error concerns an invalid product variant rather than general stock unavailability.
Common Causes
- A discontinued size or color was selected.
- The product variant changed during checkout.
- A stale shopping cart contains an outdated variant identifier.
- The selected variant is unavailable for the delivery destination.
How to Fix
1. Return to the product page.
2. Select a currently available size, color, or model.
3. Remove the old product from the cart.
4. Add the updated variant.
5. Continue checkout.
If the product page displays an available variant but checkout still fails, contact Product Catalog Support.
ERR-4030
Meaning
ERR-4030 indicates that the customer does not have permission to access the requested resource.
Common Causes
- The customer is not logged in.
- The session has expired.
- The account lacks permission to access a restricted feature.
- An account security restriction is active.
How to Fix
1. Log out of ShopEase.
2. Log in again.
3. Refresh the requested page.
4. Contact the Account Security Team if access remains restricted.
Do not attempt to access another customer's order information.
ERR-5001
Meaning
ERR-5001 indicates an unexpected internal application server failure.

The request reached the ShopEase application but could not be completed because of a server-side problem.
Common Causes
- Temporary application server failure.
- Internal service communication timeout.
- Unexpected database response.
- Application deployment interruption.
How to Fix
1. Wait 2 minutes.
2. Refresh the page.
3. Retry the operation once.
4. Check the service status page.
If the error continues for more than 15 minutes, contact Technical Support with the time of occurrence and request reference.
ERR-5002
Meaning
ERR-5002 indicates that the ShopEase database service is temporarily unavailable.

Unlike ERR-5001, this code specifically identifies a database connectivity or availability problem.
Common Causes
- Database maintenance.
- Database connection pool exhaustion.
- Temporary database network interruption.
- Database failover operation.
How to Fix
1. Avoid repeatedly submitting the same request.
2. Wait 5 minutes.
3. Refresh the page.
4. Retry the operation after service recovery.
If the issue continues for 20 minutes, Technical Support should investigate the database service.
PAY-102
Meaning
PAY-102 indicates that a UPI payment request expired before successful authentication.
Common Causes
- The customer did not approve the UPI request within the permitted time.
- The payment application was closed.
- The payment request expired during network interruption.
How to Fix
1. Return to checkout.
2. Generate a new UPI payment request.
3. Open the supported UPI application.
4. Complete payment within the displayed time.
If money was deducted, do not immediately retry. Follow the procedure in payment_issues.md.
PAY-217
Meaning
PAY-217 indicates that the payment gateway received a bank response rejecting the transaction because of an issuer-side restriction.
Common Causes
- Online transactions are disabled.
- The bank has imposed a security restriction.
- International transactions are blocked.
- The issuing bank declined the authorization request.
How to Fix
1. Verify that online transactions are enabled.
2. Check the available card balance.
3. Contact the issuing bank.
4. Retry with another supported payment method.
ShopEase cannot override a bank-issued transaction rejection.
LOGIN-301
Meaning
LOGIN-301 indicates that the customer's login session has expired.
Common Causes
- The customer remained inactive for an extended period.
- The session token expired.
- The customer logged in from another device and invalidated the existing session.
How to Fix
1. Return to the login page.
2. Enter the registered email and password.
3. Complete two-factor authentication if enabled.
4. Reopen the requested page.
Unsaved account changes may need to be entered again.
LOGIN-302
Meaning
LOGIN-302 indicates that the account has been temporarily locked after repeated unsuccessful login attempts.
Common Causes
- Five consecutive incorrect password attempts.
- Repeated failed authentication requests.
- Automated security protection.
How to Fix
Wait 30 minutes before attempting another login.

Customers can also use the Forgot Password process.

For suspected unauthorized access, contact the Account Security Team.
SHIP-410
Meaning
SHIP-410 indicates that the entered delivery postal code is not currently serviceable by ShopEase.
Common Causes
- The destination PIN code is outside the delivery network.
- Courier coverage has temporarily changed.
- The destination country is not supported.
- The selected product cannot be shipped to the address.
How to Fix
1. Verify the postal code.
2. Check the selected country and state.
3. Try another eligible delivery address.
4. Contact Shipping Support if the location should be serviceable.
SHIP-411
Meaning
SHIP-411 indicates that the courier tracking update has not been received within the expected synchronization period.

This code does not necessarily mean that the package is lost.
Common Causes
- Courier scanning delay.
- Temporary courier API interruption.
- Package movement without an updated tracking scan.
How to Fix
Wait up to 12 hours and refresh the tracking page.

If tracking remains unchanged for 5 consecutive business days, request a shipment investigation.
CART-201
Meaning
CART-201 indicates that the shopping cart contains an item whose current price differs from the price recorded when it was added.
Common Causes
- A promotional offer expired.
- Product pricing changed.
- A discount campaign ended.
- A coupon was removed.
How to Fix
Refresh the cart and review the updated product price before proceeding.

The checkout page always displays the applicable final price before payment.
CART-202
Meaning
CART-202 indicates that the shopping cart contains more units of a product than the permitted purchase quantity.
Common Causes
- The customer increased the quantity beyond the purchase limit.
- Available inventory changed.
- A product has a maximum order quantity.
How to Fix
Reduce the quantity to the permitted limit.

If the permitted quantity is unclear, contact Inventory Support.
ADDR-105
Meaning
ADDR-105 indicates that the delivery address is missing one or more required fields.
Common Causes
- Missing postal code.
- Invalid mobile number.
- Missing building or street information.
- Incorrect country selection.
How to Fix
Open Account > Address Book and edit the address.

Complete all mandatory fields and save the updated address before checkout.