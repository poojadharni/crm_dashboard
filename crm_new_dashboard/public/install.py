from pathlib import Path
import subprocess
import frappe


START_MARKER = "// CRM_NEW_DASHBOARD_START"
END_MARKER = "// CRM_NEW_DASHBOARD_END"


MENU_CODE = f"""
{START_MARKER}
  {{
    label: 'Telecalling Dashboard',
    icon: PhoneIcon,
    href: '/telecalling-dashboard/',
  }},
{END_MARKER}
"""


def bench_path():
    return Path(frappe.utils.get_bench_path())


def sidebar_file():
    return (
        bench_path()
        / "apps"
        / "crm"
        / "frontend"
        / "src"
        / "components"
        / "Layouts"
        / "AppSidebar.vue"
    )


def sidebarlink_file():
    return (
        bench_path()
        / "apps"
        / "crm"
        / "frontend"
        / "src"
        / "components"
        / "SidebarLink.vue"
    )


def rebuild_crm():

    crm_path = bench_path() / "apps" / "crm"

    subprocess.run(
        f"cd {crm_path} && yarn build",
        shell=True,
        check=False,
    )

    subprocess.run(
        f"cd {bench_path()} && bench build",
        shell=True,
        check=False,
    )


# =========================================================
# PATCH APP SIDEBAR
# =========================================================

def patch_sidebar():

    file = sidebar_file()

    if not file.exists():
        frappe.log_error("CRM AppSidebar.vue not found")
        return

    content = file.read_text()

    # Prevent duplicate sidebar menu
    if "Telecalling Dashboard" in content:
        return

    # -----------------------------------------------------
    # Add new sidebar menu
    # -----------------------------------------------------

    menu_target = """{
    label: 'Call Logs',
    icon: PhoneIcon,
    to: 'Call Logs',
  },"""

    if menu_target in content:
        content = content.replace(
            menu_target,
            menu_target + MENU_CODE
        )

    # -----------------------------------------------------
    # Pass href prop into SidebarLink
    # -----------------------------------------------------

    sidebarlink_target = """:to="link.to"
              :isCollapsed="isSidebarCollapsed\""""

    sidebarlink_replace = """:to="link.to"
              :href="link.href"
              :isCollapsed="isSidebarCollapsed\""""

    if ':href="link.href"' not in content:
        content = content.replace(
            sidebarlink_target,
            sidebarlink_replace
        )

    file.write_text(content)


def unpatch_sidebar():

    file = sidebar_file()

    if not file.exists():
        return

    content = file.read_text()

    # Remove menu block
    while START_MARKER in content and END_MARKER in content:

        start = content.find(START_MARKER)
        end = content.find(END_MARKER)

        end += len(END_MARKER)

        content = content[:start] + content[end:]

    # Remove href prop
    content = content.replace(
        ':href="link.href"\n',
        ''
    )

    file.write_text(content)


# =========================================================
# PATCH SIDEBAR LINK
# =========================================================

def patch_sidebarlink():

    file = sidebarlink_file()

    if not file.exists():
        frappe.log_error("CRM SidebarLink.vue not found")
        return

    content = file.read_text()

    if START_MARKER in content:
        return

    # -----------------------------------------------------
    # Add href prop
    # -----------------------------------------------------

    props_target = """to: String,"""

    props_replace = """to: String,
  href: String,"""

    if "href: String" not in content:
        content = content.replace(
            props_target,
            props_replace
        )

    # -----------------------------------------------------
    # Add href click handler
    # -----------------------------------------------------

    click_target = """if (props.to) {
    router.push({ name: props.to })
  }"""

    click_replace = f"""
{START_MARKER}
  if (props.href) {{
    window.location.href = props.href
    return
  }}
{END_MARKER}

  if (props.to) {{
    router.push({{ name: props.to }})
  }}
"""

    if click_target in content:
        content = content.replace(
            click_target,
            click_replace
        )

    file.write_text(content)


def unpatch_sidebarlink():

    file = sidebarlink_file()

    if not file.exists():
        return

    content = file.read_text()

    # Remove href prop
    content = content.replace(
        "href: String,\n",
        ""
    )

    # Remove click patch
    while START_MARKER in content and END_MARKER in content:

        start = content.find(START_MARKER)
        end = content.find(END_MARKER)

        end += len(END_MARKER)

        content = content[:start] + content[end:]

    file.write_text(content)


# =========================================================
# INSTALL
# =========================================================

def after_install():

    frappe.logger().info("Installing CRM New Dashboard patches")

    patch_sidebar()

    patch_sidebarlink()

    rebuild_crm()

    frappe.clear_cache()


# =========================================================
# UNINSTALL
# =========================================================

def before_uninstall():

    frappe.logger().info("Removing CRM New Dashboard patches")

    unpatch_sidebar()

    unpatch_sidebarlink()

    rebuild_crm()

    frappe.clear_cache()