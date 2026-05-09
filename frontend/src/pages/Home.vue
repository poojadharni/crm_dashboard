<template>
  <div class="p-4 bg-gray-100 ">

    <!-- HEADER -->
    <div class="flex justify-between items-center mb-2 bg-[#2c4a63] text-white px-3 py-2 rounded-lg">
      <h1 class="text-sm font-semibold">📞 Telecalling Dashboard</h1>
      <div class="flex items-center gap-3">
        <button class="bg-blue-500 text-xs px-3 py-1 rounded">+ New Call</button>
        <button class="bg-gray-500 text-xs px-3 py-1 rounded">Filters</button>
        <div class="w-7 h-7 bg-white rounded-full"></div>
      </div>
    </div>

    <!-- TOP CARDS -->
    <div class="grid grid-cols-4 gap-3 mb-2">
      <div class="card bg-blue-500">
        <p>Total Calls Today</p>
        <h2>150</h2>
      </div>
      <div class="card bg-green-500">
        <p>Connected Calls</p>
        <h2>95</h2>
      </div>
      <div class="card bg-orange-500">
        <p>New Leads</p>
        <h2>{{ newLeads }}</h2>
      </div>
      <div class="card bg-purple-500">
        <p>Converted Leads</p>
        <h2>12</h2>
      </div>
    </div>

    <!-- ROW 2 -->
    <div class="grid grid-cols-2 gap-3 mb-2">

      <!-- CHART -->
      <div class="box">
        <h3 class="title">Call Activity</h3>
        <apexchart type="area" height="230" :options="lineOptions" :series="lineSeries" />
      </div>

      <!-- TABLE -->
      <div class="box">
        <h3 class="title">Agent Performance</h3>

        <table class="w-full text-sm mt-2 border-collapse">
          <thead>
            <tr class="bg-gray-100 text-gray-600">
              <th class="p-2 text-left">Agent</th>
              <th class="p-2 text-left">Calls</th>
              <th class="p-2 text-left">Conversions</th>
              <th class="p-2 text-left">Conv. Rate</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="a in agents" :key="a.name" class="border-b hover:bg-gray-50">
              <td class="p-2 font-medium text-gray-700">{{ a.name }}</td>
              <td class="p-2">{{ a.calls }}</td>
              <td class="p-2">{{ a.conv }}</td>
              <td class="p-2">{{ a.rate }}</td>
            </tr>
          </tbody>
        </table>

      </div>
    </div>

    <!-- ROW 3 -->
    <div class="grid grid-cols-3 gap-4">

      <!-- FUNNEL -->
      <div class="box">
        <h3 class="title">Lead Funnel</h3>

        <div class="flex flex-col items-center gap-2 mt-3">

          <div class="funnel f1">
            <span>New Leads</span>
            <h2>{{ newLeads }}</h2>
          </div>

          <div class="funnel f2">
            <span>Contacted</span>
            <b>35</b>
          </div>

          <div class="funnel f3">
            <span>Interested</span>
            <b>20</b>
          </div>

          <div class="funnel f4">
            <span>Converted</span>
            <b>12</b>
          </div>

        </div>
      </div>

      <!-- FOLLOW UPS -->
      <div class="box">
        <h3 class="title">Follow-Up Tasks</h3>

        <div class="space-y-2 text-sm mt-2">

          <div class="task">
            <span>Call Mr. Sharma</span>
            <span class="tag green">Due Today</span>
          </div>

          <div class="task">
            <span>Follow up with Meera</span>
            <span class="tag red">Overdue</span>
          </div>

          <div class="task">
            <span>Send info to Rakesh</span>
            <span class="tag blue">Completed</span>
          </div>

        </div>
      </div>

      <!-- PIE -->
      <div class="box">
        <h3 class="title">Call Outcomes</h3>
        <apexchart type="pie" height="230" :options="pieOptions" :series="pieSeries" />
      </div>

    </div>

    <!-- FOOTER -->
    <div class="grid grid-cols-2 gap-4 mt-3">

      <!-- SCRIPT -->
      <div class="box h-[120px]">
        <h3 class="title mb-2">Quick Call Script</h3>

        <div class="bg-gray-100 border rounded-md p-3 text-xs text-gray-600 leading-relaxed">
          "Hello, this is [Your Name] from [Hospital].<br />
          I wanted to check if you need any assistance..."
        </div>
      </div>

      <!-- NOTES -->
      <div class="box h-[120px] flex flex-col">
        <h3 class="title mb-2">Call Notes</h3>

        <input type="text" placeholder="Add your notes here..." class="border rounded px-2 py-1 text-xs flex-1" />

        <div class="flex justify-end mt-2">
          <button class="bg-blue-500 text-white text-xs px-4 py-1 rounded">
            Save
          </button>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";

/* =========================
   TOP CARD VALUES
========================= */
const totalCalls = ref(0);
const connectedCalls = ref(0);
const newLeads = ref(0);
const convertedLeads = ref(0);

/* =========================
   LEADS DATA
========================= */
const leads = ref([]);

/* =========================
   AGENT TABLE
========================= */
const agents = ref([
  { name: "Sarah", calls: 45, conv: 8, rate: "17.8%" },
  { name: "Amit", calls: 38, conv: 6, rate: "15.8%" },
  { name: "Priya", calls: 32, conv: 4, rate: "12.5%" }
]);

/* =========================
   FETCH DASHBOARD DATA
========================= */
const fetchDashboardData = async () => {
  try {

    /* -------------------------
       TOTAL CALLS
    ------------------------- */
    const totalRes = await fetch(
      "/api/method/frappe.client.get_count?doctype=Call Log"
    );

    const totalData = await totalRes.json();

    totalCalls.value = totalData.message || 0;

    /* -------------------------
       CONNECTED CALLS
    ------------------------- */
    const connectedRes = await fetch(
      '/api/method/frappe.client.get_count?doctype=Call Log&filters=[["status","=","Connected"]]'
    );

    const connectedData = await connectedRes.json();

    connectedCalls.value = connectedData.message || 0;

    /* -------------------------
       CRM LEADS API
    ------------------------- */
    const leadRes = await fetch(
      "/api/method/crm.api.doc.get_data"
    );

    const leadData = await leadRes.json();

    // STORE FULL DATA
    leads.value = leadData.message.data || [];

    // TOTAL NEW LEADS
    newLeads.value = leads.value.length;

    /* -------------------------
       CONVERTED LEADS
    ------------------------- */
    convertedLeads.value = leads.value.filter(
      (lead) => lead.status === "Converted"
    ).length;

    console.log("Leads:", leads.value);

  } catch (error) {
    console.error("Dashboard API Error:", error);
  }
};

/* =========================
   PAGE LOAD
========================= */
onMounted(() => {
  fetchDashboardData();
});

/* =========================
   LINE CHART
========================= */
const lineSeries = ref([
  {
    name: "Calls",
    data: [10, 15, 25, 8, 12, 18, 10]
  }
]);

const lineOptions = ref({
  chart: {
    toolbar: {
      show: false
    }
  },

  stroke: {
    curve: "smooth"
  },

  colors: ["#3b82f6"],

  fill: {
    opacity: 0.2
  },

  xaxis: {
    categories: [
      "9AM",
      "10AM",
      "11AM",
      "1PM",
      "2PM",
      "4PM",
      "6PM"
    ]
  }
});

/* =========================
   PIE CHART
========================= */
const pieSeries = ref([30, 25, 20, 25]);

const pieOptions = ref({
  labels: [
    "Interested",
    "Not Interested",
    "Callback",
    "Wrong Number"
  ],

  colors: [
    "#22c55e",
    "#ef4444",
    "#f59e0b",
    "#3b82f6"
  ],

  legend: {
    position: "bottom"
  }
});
</script>

<style scoped>
.card {
  @apply text-white p-4 rounded-lg text-sm;
}

.card h2 {
  @apply text-xl font-bold mt-1;
}

.box {
  @apply bg-white p-4 rounded-lg shadow-sm;
}

.title {
  @apply text-sm font-semibold text-gray-700;
}

/* TASK */
.task {
  @apply flex justify-between items-center border rounded-md px-3 py-2;
}

/* TAGS */
.tag {
  @apply text-xs px-2 py-0.5 rounded;
}

.green {
  @apply bg-green-100 text-green-600;
}

.red {
  @apply bg-red-100 text-red-600;
}

.blue {
  @apply bg-blue-100 text-blue-600;
}

/* FUNNEL */
.funnel {
  @apply text-white text-xs py-2 text-center font-medium;
}

.f1 {
  width: 100%;
  background: #3b82f6;
  clip-path: polygon(0 0, 100% 0, 90% 100%, 10% 100%);
}

.f2 {
  width: 85%;
  background: #10b981;
  clip-path: polygon(5% 0, 95% 0, 85% 100%, 15% 100%);
}

.f3 {
  width: 70%;
  background: #f59e0b;
  clip-path: polygon(10% 0, 90% 0, 80% 100%, 20% 100%);
}

.f4 {
  width: 55%;
  background: #8b5cf6;
  clip-path: polygon(15% 0, 85% 0, 75% 100%, 25% 100%);
}
</style>