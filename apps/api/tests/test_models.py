import pytest
from sqlalchemy.exc import IntegrityError

from app.organizations.models import Membership, Organization, User


def test_membership_is_unique(session):
    organization = Organization(name="Test Organization")
    user = User(email="user@example.com", password_hash="test-hash")

    session.add_all([organization, user])
    session.flush()

    session.add(
        Membership(
            user_id=user.id,
            organization_id=organization.id,
            role="member",
        )
    )
    session.flush()

    session.add(
        Membership(
            user_id=user.id,
            organization_id=organization.id,
            role="admin",
        )
    )

    with pytest.raises(IntegrityError):
        session.flush()

    session.rollback()
