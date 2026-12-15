# Test Cases: SauceDemo (https://www.saucedemo.com)

Test data: users `standard_user` / `locked_out_user`, password `secret_sauce`.
Each case maps to an automated test in `tests/`. Run each one manually once, then record the result in the last column.

| ID | Module | Scenario | Steps | Expected Result | Priority | Automated test | Actual result |
|----|--------|----------|-------|-----------------|----------|----------------|---------------|
| TC01 | Login | Valid login | Open site; enter standard_user and secret_sauce; click Login | Products page opens | High | test_valid_login | |
| TC02 | Login | Locked-out user | Enter locked_out_user and secret_sauce; click Login | Error: user has been locked out | High | test_invalid_login[locked_out_user] | |
| TC03 | Login | Wrong password | Enter standard_user and a wrong password; click Login | Error: username and password do not match | High | test_invalid_login[wrong_password] | |
| TC04 | Login | Empty username | Leave username blank; enter password; click Login | Error: Username is required | Medium | test_invalid_login[empty_username] | |
| TC05 | Login | Empty password | Enter username; leave password blank; click Login | Error: Password is required | Medium | test_invalid_login[empty_password] | |
| TC06 | Login | Logout | Log in; open menu; click Logout | Login page is shown | Medium | test_logout | |
| TC07 | Inventory | All products shown | Log in as standard_user | 6 products are listed | High | test_all_products_displayed | |
| TC08 | Inventory | Sort price low to high | Choose "Price (low to high)" | Prices in ascending order | Medium | test_sort_price_low_to_high | |
| TC09 | Inventory | Sort price high to low | Choose "Price (high to low)" | Prices in descending order | Medium | test_sort_price_high_to_low | |
| TC10 | Inventory | Sort name Z to A | Choose "Name (Z to A)" | Names in reverse alphabetical order | Medium | test_sort_name_z_to_a | |
| TC11 | Cart | Add one item | Click Add to cart on Sauce Labs Backpack | Cart badge shows 1 | High | test_add_single_item_updates_badge | |
| TC12 | Cart | Add two items | Add Backpack and Bike Light | Cart badge shows 2 | Medium | test_add_multiple_items_updates_badge | |
| TC13 | Cart | Item appears in cart | Add Backpack; open cart | Backpack is listed in the cart | High | test_added_item_appears_in_cart | |
| TC14 | Cart | Remove item | Add Backpack; open cart; click Remove | Cart is empty | Medium | test_remove_item_from_cart | |
| TC15 | Checkout | Complete purchase | Add Backpack; Cart; Checkout; fill details; Continue; Finish | "Thank you for your order!" is shown | High | test_complete_checkout_flow | |
| TC16 | Checkout | First name missing | Fill last name and postal code only; Continue | Error: First Name is required | Medium | test_checkout_requires_all_fields[missing_first_name] | |
| TC17 | Checkout | Last name missing | Fill first name and postal code only; Continue | Error: Last Name is required | Medium | test_checkout_requires_all_fields[missing_last_name] | |
| TC18 | Checkout | Postal code missing | Fill first and last name only; Continue | Error: Postal Code is required | Medium | test_checkout_requires_all_fields[missing_postal_code] | |

## Bug report template (use in Jira)

- **Summary:** short description of the problem
- **Environment:** browser and version, OS, URL
- **Steps to reproduce:** numbered steps
- **Expected result / Actual result**
- **Severity / Priority:** Critical, High, Medium or Low
- **Attachments:** screenshot or video

Tip: the demo site has intentionally buggy users such as `problem_user` and `performance_glitch_user`. Log in as them and run the same flows manually to find real defects you can report in Jira.
