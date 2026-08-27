# delete-data.py
def delete_user_data(user_id):
    """GDPR Right to Erasure (Article 17)"""
    
    # Delete from primary database
    delete_user_from_db(user_id)
    
    # Delete from S3
    s3 = boto3.client('s3')
    s3.delete_objects(
        Bucket='user-data-bucket',
        Delete={'Objects': [{'Key': f'users/{user_id}/'}]}
    )
    
    # Anonymize logs
    anonymize_logs(user_id)
    
    return {'status': 'deleted', 'user_id': user_id}
