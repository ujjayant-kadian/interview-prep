"""Registry of all interview-prep topic sections."""

from topics.aws import SECTION as _aws
from topics.system_design import SECTION as _system_design
from topics.concurrency import SECTION as _concurrency
from topics.database_sql import SECTION as _database_sql
from topics.os_networking import SECTION as _os_networking
from topics.behavioral import SECTION as _behavioral

SECTIONS = {
    "aws": _aws,
    "system_design": _system_design,
    "concurrency": _concurrency,
    "database_sql": _database_sql,
    "os_networking": _os_networking,
    "behavioral": _behavioral,
}
