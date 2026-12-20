Broke: valid JSON that was a list crashed the validator, and "true" counted as a number.
Fixed: checked isinstance(data, dict) before .get(), and rejected booleans with isinstance(score, bool).
