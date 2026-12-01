# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

from django.contrib.postgres.lookups import Unaccent
from django.contrib.postgres.operations import UnaccentExtension
from django.db import migrations
from django.db.models.functions import Lower


class Migration(migrations.Migration):
    dependencies = [("attachments", "0008_auto_20170201_1053")]

    operations = [
        UnaccentExtension(),
        migrations.AlterModelOptions(
            name="attachment",
            options={
                "ordering": [Lower(Unaccent("name")), "id"],
                "verbose_name": "attachment",
                "verbose_name_plural": "attachments",
            },
        ),
    ]
