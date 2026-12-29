FinOpsFlow Dashboard Chart Testing Report

Overview

The FinOpsFlow Cloud Cost Intelligence Dashboard was tested to verify its charts, interactive filters, and KPI calculations.

Dashboard Testing

The dashboard was successfully launched using Streamlit. The dataset loaded correctly after fixing the relative file path.

Chart Validation

The following charts were checked:

- Cloud Provider-wise Expenditure
- Team-wise Expenditure
- Service-wise Expenditure

All three charts displayed data correctly when the filters were set to All.

KPI Validation

The Total Cloud Cost, Average Cloud Cost, and Total Transactions metrics were checked. The transaction KPI uses the sum of the transactions column in the filtered dataset.

Filter Validation

Cloud provider, team, and service filters were tested. The dashboard updated its displayed records and charts according to the selected filters.

Conclusion

The dashboard charts and KPI calculations are functioning as expected during the tests performed. This testing improves the reliability of the FinOpsFlow dashboard and helps identify issues before final project submission.