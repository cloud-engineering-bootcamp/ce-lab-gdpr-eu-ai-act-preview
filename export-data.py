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