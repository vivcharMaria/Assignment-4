deposit_account = {
"client_id": "C1025",
"balance": 5000.0,
"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True
}

sum = deposit_account ["balance"] * deposit_account ["interest_rate"]
print (sum)
deposit_account ["balance"] = sum + deposit_account ["balance"]
deposit_account ["last_update_type:"] = "interest accrual"
deposit_account ["is_active"] = "False"

for key in deposit_account:
    print (key, deposit_account[key])