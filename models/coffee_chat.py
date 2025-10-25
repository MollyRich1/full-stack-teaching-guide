"""
CoffeeChat model for tracking pledge coffee meetings.

This model represents coffee chat logs that pledges can create to track
their meetings with other members. This is an optional feature that can
be enabled/disabled based on requirements.
"""

from datetime import datetime
from app import db


class CoffeeChat(db.Model):
    """
    CoffeeChat model for tracking pledge coffee meetings.
    
    Allows pledges to log coffee chats with other members, including
    partner name, date, and notes. This helps track networking progress.
    """
    
    __tablename__ = 'coffee_chats'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True)
    
    # Foreign key to pledge
    pledge_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Chat information
    partner_name = db.Column(db.String(100), nullable=False)
    date = db.Column(db.Date, nullable=False)
    notes = db.Column(db.Text, nullable=True)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def get_partner_display(self):
        """
        Get formatted partner name for display.
        
        Returns:
            str: Formatted partner name
        """
        return self.partner_name.title()
    
    def get_date_display(self):
        """
        Get formatted date for display.
        
        Returns:
            str: Formatted date string
        """
        return self.date.strftime('%B %d, %Y')
    
    def __repr__(self):
        """String representation of CoffeeChat object."""
        return f'<CoffeeChat {self.partner_name} on {self.date}>'
