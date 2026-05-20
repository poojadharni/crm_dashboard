console.log("CRM SIDEBAR JS LOADED");

frappe.ready(() => {

    const addSidebarLink = () => {

        // CRM sidebar container
        let sidebar = document.querySelector('.standard-sidebar-section');

        if (!sidebar) return;

        // Prevent duplicate
        if (document.getElementById('crm-dashboard-link')) return;

        let item = document.createElement('div');

        item.id = 'crm-dashboard-link';

        item.innerHTML = `
            <a href="/" class="item-anchor">
                <div class="flex items-center p-2">
                    <span style="margin-right:8px;">📞</span>
                    <span>CRM Dashboard</span>
                </div>
            </a>
        `;

        sidebar.appendChild(item);
    };

    setTimeout(addSidebarLink, 2000);

});