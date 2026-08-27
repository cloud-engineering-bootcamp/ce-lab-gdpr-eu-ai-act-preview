# SOLUTION | Lab M8.07 - GDPR & EU AI Act Data Protection Preview

## Overview

In this lab, GDPR data protection controls were implemented by:

- Creating a **data export function** for the GDPR Right to Access.
- Creating a **data deletion function** for the GDPR Right to Erasure.
- Defining an **EU-only AWS data residency policy** with Terraform.
- Creating **GDPR compliance documentation** covering processing activities, security measures, data subject rights, breach handling, and DPO contact information.

---

## Step 1: Implement Data Export API

Created the file:

```text
export-data.py
```

The function gathers a user's profile, order, and activity information and exports the collected data into a JSON file.

```python
# export-data.py
import boto3
import json


def export_user_data(user_id):
    """GDPR Right to Access (Article 15)"""

    # Gather data from all systems
    user_data = {
        'profile': get_user_profile(user_id),
        'orders': get_user_orders(user_id),
        'activity': get_user_activity(user_id)
    }

    # Generate JSON export
    export_file = f'user-data-{user_id}.json'

    with open(export_file, 'w') as f:
        json.dump(user_data, f, indent=2)

    return export_file
```

### What this implements

This function supports the **GDPR Right to Access under Article 15** by collecting personal information associated with a user and generating a portable JSON export.

The exported file follows this naming format:

```text
user-data-<user_id>.json
```

### Evidence

![Step 1 - Implement Data Export API](screenshots/01-implement-data-export-api.png)

---

## Step 2: Implement Data Deletion API

Created the file:

```text
delete-data.py
```

The deletion function removes user data from the primary database and S3 storage, then anonymizes related logs.

```python
# delete-data.py
import boto3


def delete_user_data(user_id):
    """GDPR Right to Erasure (Article 17)"""

    # Delete from primary database
    delete_user_from_db(user_id)

    # Delete from S3
    s3 = boto3.client('s3')
    s3.delete_objects(
        Bucket='user-data-bucket',
        Delete={
            'Objects': [
                {'Key': f'users/{user_id}/'}
            ]
        }
    )

    # Anonymize logs
    anonymize_logs(user_id)

    return {
        'status': 'deleted',
        'user_id': user_id
    }
```

### What this implements

This function supports the **GDPR Right to Erasure under Article 17**.

The deletion workflow performs three actions:

1. Deletes the user from the primary database.
2. Deletes the user's associated data from the S3 bucket.
3. Anonymizes logs associated with the user.

After successful completion, the function returns:

```python
{
    'status': 'deleted',
    'user_id': user_id
}
```

### Evidence

![Step 2 - Implement Data Deletion API](screenshots/02-implement-data-deletion-api.png)

---

## Step 3: Ensure EU Data Residency

Created the Terraform configuration:

```text
terraform-eu-data-residency.tf
```

The AWS provider is configured to use the Ireland region:

```hcl
provider "aws" {
  region = "eu-west-1"
}
```

A Service Control Policy was also defined to deny resource operations outside the approved EU AWS regions.

```hcl
# Terraform - EU-only resources
provider "aws" {
  region = "eu-west-1" # Ireland
}

# Service Control Policy to prevent non-EU resources
resource "aws_organizations_policy" "eu_only" {
  name = "eu-data-residency"

  content = jsonencode({
    Version = "2012-10-17"

    Statement = [{
      Effect   = "Deny"
      Action   = "*"
      Resource = "*"

      Condition = {
        StringNotEquals = {
          "aws:RequestedRegion" = [
            "eu-west-1",
            "eu-west-2",
            "eu-west-3",
            "eu-central-1",
            "eu-north-1"
          ]
        }
      }
    }]
  })
}
```

### Allowed AWS regions

The policy permits operations in the following EU regions:

| Region | Location |
|---|---|
| `eu-west-1` | Ireland |
| `eu-west-2` | London |
| `eu-west-3` | Paris |
| `eu-central-1` | Frankfurt |
| `eu-north-1` | Stockholm |

Any request targeting a different AWS region is denied by the policy condition.

### Evidence

![Step 3 - Ensure EU Data Residency](screenshots/03-ensure-eu-data-residency.png)

> **Note:** Defining an AWS Organizations SCP creates the policy. In a production environment, the SCP must also be attached to the appropriate AWS Organization root, Organizational Unit, or account for the restriction to be enforced.

---

## Step 4: Document GDPR Compliance

Created:

```text
gdpr-compliance-doc.md
```

with the following compliance documentation:

```markdown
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
```

### What is documented

The compliance document records:

- the legal basis for processing;
- categories of personal data processed;
- data retention requirements;
- AWS as a data processor;
- encryption and access-control measures;
- EU data residency;
- audit logging;
- GDPR data subject rights;
- breach notification procedures;
- Data Protection Officer contact information.

### Evidence

![Step 4 - Document GDPR Compliance](screenshots/04-document-gdpr-compliance.png)

---

## Final Project Structure

The completed repository contains the required implementation files:

```text
ce-lab-gdpr-eu-ai-act-preview/
├── screenshots/
│   ├── 01-implement-data-export-api.png
│   ├── 02-implement-data-deletion-api.png
│   ├── 03-ensure-eu-data-residency.png
│   └── 04-document-gdpr-compliance.png
├── .gitignore
├── delete-data.py
├── export-data.py
├── gdpr-compliance-doc.md
├── README.md
├── SOLUTION.md
└── terraform-eu-data-residency.tf
```

---

## Verification Checklist

- [x] Data export API implemented.
- [x] GDPR Right to Access documented.
- [x] Data deletion API implemented.
- [x] GDPR Right to Erasure documented.
- [x] S3 deletion logic included.
- [x] Log anonymization included.
- [x] AWS provider configured for `eu-west-1`.
- [x] EU-only AWS Organizations policy configured.
- [x] GDPR compliance documentation created.
- [x] Technical and organizational measures documented.
- [x] GDPR data subject rights documented.
- [x] Breach notification process documented.

---

## Result

The lab requirements were completed successfully. The solution demonstrates core GDPR controls for **data access, erasure, residency, security, auditability, and compliance documentation** using Python, AWS services, and Terraform.
