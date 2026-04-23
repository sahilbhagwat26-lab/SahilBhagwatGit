#!/usr/bin/env python
import os
import sys
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travelling.settings')
django.setup()

print("Django setup complete\n")

# Try importing just the chat models file content
try:
    print("Reading chat/models.py file directly...")
    with open('chat/models.py', 'r') as f:
        content = f.read()
    print(f"File length: {len(content)} characters")
    print(f"Files first 200 chars:\n{content[:200]}\n")
    
    # Try executing the imports from the file
    print("About to execute the imports from chat/models.py...")
    exec("""
from django.db import models
from django.contrib.auth.models import User
print("  ✓ Basic Django imports work")

from guide.models import Guide
print("  ✓ Guide import works")

from django.utils import timezone
from datetime import timedelta
print("  ✓ timezone and timedelta imports work")

def default_expiry():
    return timezone.now() + timedelta(minutes=3)

class GuideRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=10,
        choices=[
            ('pending', 'Pending'),
            ('accepted', 'Accepted'),
            ('rejected', 'Rejected'),
            ('time_out', 'Timed Out')
        ],
        default='pending'
    )
    created_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField(default=default_expiry)

    def __str__(self):
        return f"Request from {self.user.username} to {self.guide.name}"

print("  ✓ GuideRequest class defined successfully")
print(f"  GuideRequest: {GuideRequest}")
""")
    
    print("\n✓ Manual execution successful!")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
