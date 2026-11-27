# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

import pytest
from django.urls import reverse

from settings.common import MIDDLEWARE as DEPLOYMENT_MIDDLEWARE
from tests import factories as f


@pytest.mark.django_db
def test_attachment_search_requires_authentication_and_accepts_login_token(client, settings):
    settings.MIDDLEWARE = DEPLOYMENT_MIDDLEWARE

    user = f.UserFactory.create()
    project = f.ProjectFactory.create(owner=user)
    f.MembershipFactory.create(project=project, user=user, is_admin=True)
    status = f.UserStoryStatusFactory.create(project=project)
    story = f.UserStoryFactory.create(project=project, status=status)
    f.UserStoryFactory.create(project=project, status=status)
    f.UserStoryAttachmentFactory.create(
        project=project,
        content_object=story,
        name="maintenance manual",
    )
    url = reverse("userstories-list")
    query = {"project": project.pk, "q": "maintenance manual"}

    blocked = client.get(url, query)
    assert blocked.status_code == 401
    assert blocked.json()["_error_type"] == "taiga.base.exceptions.NotAuthenticated"

    login = client.post(reverse("auth-list"), {
        "username": user.username,
        "password": user.username,
        "type": "normal",
    })
    assert login.status_code == 200

    response = client.get(url, query, HTTP_AUTHORIZATION=f"Bearer {login.data['auth_token']}")
    assert response.status_code == 200
    assert [item["id"] for item in response.data] == [story.pk]
