
# GDPR Compliance Documentation

## Data Processing Activities

- **Lawful Basis:** Consent and Contract
- **Data Categories:** Name, email, orders, activity logs
- **Retention Period:** 2 years after last activity
- **Data Processors:** AWS (DPA signed)

## Technical Measures

1. **Encryption:** All data encrypted at rest (S3, RDS)
2. **Access Control:** IAM policies, MFA required
3. **Data Residency:** EU customer data stored in eu-west-1
4. **Logging:** CloudTrail enabled for audit trail

## Data Subject Rights Implementation

- **Right to Access:** `/api/gdpr/export` endpoint
- **Right to Erasure:** `/api/gdpr/delete` endpoint
- **Right to Rectification:** User profile update API
- **Right to Portability:** JSON export format

## Breach Notification Process

1. Detection: GuardDuty, Security Hub
2. Notification: Within 72 hours to DPA
3. User notification: If high risk

## Data Protection Officer

- Contact: dpo@example.com
