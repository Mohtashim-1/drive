import frappe

from drive.utils import get_descendants_of


def execute():
    restricted_folders = frappe.get_all(
        "Drive File",
        filters={"is_group": 1, "allow_download": 0},
        pluck="name",
    )
    for folder in restricted_folders:
        descendants = get_descendants_of(folder)
        if not descendants:
            continue
        DriveFile = frappe.qb.DocType("Drive File")
        frappe.qb.update(DriveFile).set(DriveFile.allow_download, 0).where(DriveFile.name.isin(descendants)).run()
