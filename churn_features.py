def add_features(X):
    X = X.copy()

    X["usage_per_contact"] = (
        X["seconds_of_use"] /
        (X["distinct_called_numbers"] + 1)
    )

    X["sms_per_use"] = (
        X["frequency_of_sms"] /
        (X["frequency_of_use"] + 1)
    )

    X["failed_call_ratio"] = (
        X["call_failure"] /
        (X["frequency_of_use"] + 1)
    )

    return X
