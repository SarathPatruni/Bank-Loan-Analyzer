from rag_explain import explain

sample_customer = {
    "Age": 35,
    "Income": 60000,
    "CreditScore": 720,
    "LoanAmount": 500000,
    "Employment": "Private"
}

decision = 1  # pretend model approved

print(explain(decision, sample_customer))
