<template>
  <div class="p-4 bg-gray-100 min-h-screen">

    <!-- HEADER -->
    <div
      class="flex flex-col lg:flex-row lg:justify-between lg:items-center gap-4 mb-4 bg-[#2c4a63] text-white px-4 py-3 rounded-lg">

      <!-- TITLE -->
      <h1 class="text-lg font-semibold text-center lg:text-left">
        📞 Telecalling Dashboard
      </h1>

      <!-- RIGHT SECTION -->
      <div class="flex flex-col sm:flex-row sm:flex-wrap items-center gap-3 w-full lg:w-auto">


        <!-- DATE FILTER -->
        <div class="flex flex-col sm:flex-row items-center gap-2 w-full sm:w-auto">

          <!-- FROM DATE -->
          <input type="date" v-model="fromDate" class="text-black text-xs px-2 py-2 rounded border w-full sm:w-auto" />

          <!-- TO DATE -->
          <input type="date" v-model="toDate" class="text-black text-xs px-2 py-2 rounded border w-full sm:w-auto" />

          <!-- APPLY FILTER -->
          <button @click="activeButton = 'filter'; fetchDashboardData()" :class="[
            activeButton === 'filter'
              ? 'bg-blue-500'
              : 'bg-gray-500',
            'text-xs px-3 py-2 rounded w-full sm:w-auto transition duration-200 text-white'
          ]">
            Apply Filter
          </button>

        </div>
      </div>
    </div>

    <!-- TOP CARDS -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4 mb-4">

      <div class="card bg-blue-500">
        <p>Total Calls</p>
        <h2>{{ totalCalls }}</h2>
      </div>

      <div class="card bg-green-500">
        <p>Connected Calls</p>
        <h2>{{ connectedCalls }}</h2>
      </div>

      <div class="card bg-orange-500">
        <p>New Leads</p>
        <h2>{{ newLeads }}</h2>
      </div>

      <div class="card bg-purple-500">
        <p>Converted Leads</p>
        <h2>{{ totalDeals }}</h2>
      </div>

    </div>

    <!-- ROW 2 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4 mb-4">

      <!-- CHART -->
      <div class="box">

        <h3 class="title">
          Call Activity
        </h3>

        <apexchart type="area" height="250" :options="lineOptions" :series="lineSeries" />

      </div>

      <!-- AGENT TABLE -->
      <div class="box">

        <h3 class="title">
          Agent Performance
        </h3>

        <table class="w-full text-sm mt-3 border-collapse">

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

              <td class="p-2 font-medium text-gray-700">
                {{ a.name }}
              </td>

              <td class="p-2">
                {{ a.calls }}
              </td>

              <td class="p-2">
                {{ a.conv }}
              </td>

              <td class="p-2">
                {{ a.rate }}
              </td>

            </tr>

          </tbody>

        </table>

      </div>

    </div>

    <!-- LEADS TABLE -->
    <div class="box mb-4">

      <h3 class="title mb-3">
        Filtered Leads
      </h3>

      <table class="w-full text-sm">

        <thead>
          <tr class="bg-gray-100">
            <th class="p-2 text-left">Lead</th>
            <th class="p-2 text-left">Status</th>
            <th class="p-2 text-left">Owner</th>
            <th class="p-2 text-left">Date</th>
          </tr>
        </thead>

        <tbody>

          <tr v-for="lead in leads" :key="lead.name" class="border-b">

            <td class="p-2">
              {{ lead.first_name }}
            </td>

            <td class="p-2">
              {{ lead.status }}
            </td>

            <td class="p-2">
              {{ lead.owner }}
            </td>

            <td class="p-2">
              {{ lead.modified }}
            </td>

          </tr>

        </tbody>

      </table>

    </div>

    <!-- ROW 3 -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">

      <!-- FUNNEL -->
      <div class="box">

        <h3 class="title">
          Lead Funnel
        </h3>

        <div class="flex flex-col items-center gap-2 mt-4">

          <div class="funnel f1">
            <span>New Leads</span>
            <h2>{{ newLeads }}</h2>
          </div>

          <div class="funnel f2">
            <span>Contacted</span>
            <h2>{{ connectedCalls }}</h2>
          </div>

          <div class="funnel f3">
            <span>Nurture</span>
            <h2>2</h2>
          </div>

          <div class="funnel f4">
            <span>Converted</span>
            <h2>{{ totalDeals }}</h2>
          </div>

        </div>

      </div>

      <!-- FOLLOWUP -->
      <div class="box">

        <h3 class="title">
          Follow-Up Tasks
        </h3>

        <div class="space-y-2 text-sm mt-3">

          <div class="task">
            <span>Call Mr. Sharma</span>
            <span class="tag green">
              Due Today
            </span>
          </div>

          <div class="task">
            <span>Follow up with Meera</span>
            <span class="tag red">
              Overdue
            </span>
          </div>

          <div class="task">
            <span>Send info to Rakesh</span>
            <span class="tag blue">
              Completed
            </span>
          </div>

        </div>

      </div>

      <!-- PIE CHART -->
      <div class="box">

        <h3 class="title">
          Call Outcomes
        </h3>

        <apexchart type="pie" height="250" :options="pieOptions" :series="pieSeries" />

      </div>

    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";

/* =========================
   DATE FILTER
========================= */
const activeButton = ref("")

const fromDate = ref("");
const toDate = ref("");

/* =========================
   TOP CARDS
========================= */
const totalCalls = ref(0);
const connectedCalls = ref(0);
const newLeads = ref(0);
const convertedLeads = ref(0);
const totalDeals = ref(0);

/* =========================
   LEADS DATA
========================= */
const leads = ref([]);

/* =========================
   DEALS DATA
========================= */
const deals = ref([]);

/* =========================
   AGENTS
========================= */
const agents = ref([]);
/* =========================
   FETCH DASHBOARD DATA
========================= */
const fetchDashboardData = async () => {

  try {

    /* =========================
       DATE FILTERS
    ========================= */

    const dateFilters = [];

    if (fromDate.value) {

      dateFilters.push([
        "modified",
        ">=",
        fromDate.value
      ]);

    }

    if (toDate.value) {

      dateFilters.push([
        "modified",
        "<=",
        toDate.value + " 23:59:59"
      ]);

    }

    /* =========================
   CALL OUTCOMES WITH FILTER
========================= */

    const outcomeFilters = [];

    // FROM DATE
    if (fromDate.value) {

      outcomeFilters.push([
        "modified",
        ">=",
        fromDate.value
      ]);

    }

    // TO DATE
    if (toDate.value) {

      outcomeFilters.push([
        "modified",
        "<=",
        toDate.value + " 23:59:59"
      ]);

    }

    const callOutcomeRes = await fetch(
      `/api/resource/CRM Call Log?filters=${encodeURIComponent(
        JSON.stringify(outcomeFilters)
      )}&fields=${encodeURIComponent(
        JSON.stringify([
          "name",
          "status",
          "modified"
        ])
      )}`
    );

    const callOutcomeData =
      await callOutcomeRes.json();

    const calls =
      callOutcomeData.data || [];

    /* =========================
       STATUS COUNTS
    ========================= */

    const completedCalls =
      calls.filter(
        c => c.status === "Completed"
      ).length;

    const noAnswerCalls =
      calls.filter(
        c => c.status === "No Answer"
      ).length;

    const busyCalls =
      calls.filter(
        c => c.status === "Busy"
      ).length;

    const failedCalls =
      calls.filter(
        c => c.status === "Failed"
      ).length;

    /* =========================
       UPDATE PIE CHART
    ========================= */

    pieSeries.value = [
      completedCalls,
      noAnswerCalls,
      busyCalls,
      failedCalls
    ];

    console.log(
      "Filtered Call Outcomes:",
      pieSeries.value
    );

    /* =========================
       TOTAL CALLS WITH DATE FILTER
    ========================= */

    const totalFilters = [];

    // FROM DATE
    if (fromDate.value) {

      totalFilters.push([
        "modified",
        ">=",
        fromDate.value
      ]);

    }

    // TO DATE
    if (toDate.value) {

      totalFilters.push([
        "modified",
        "<=",
        toDate.value + " 23:59:59"
      ]);

    }

    const totalRes = await fetch(
      `/api/resource/CRM Call Log?filters=${encodeURIComponent(
        JSON.stringify(totalFilters)
      )}&fields=${encodeURIComponent(
        JSON.stringify(["name"])
      )}`
    );

    const totalData =
      await totalRes.json();

    totalCalls.value =
      totalData.data?.length || 0;

    console.log(
      "Total Calls:",
      totalData.data
    );



    /* =========================
   CONNECTED CALLS
========================= */

    const callFilters = [];

    // FROM DATE
    if (fromDate.value) {

      callFilters.push([
        "modified",
        ">=",
        fromDate.value
      ]);

    }

    // TO DATE
    if (toDate.value) {

      callFilters.push([
        "modified",
        "<=",
        toDate.value + " 23:59:59"
      ]);

    }

    const connectedRes = await fetch(
      `/api/resource/CRM Call Log?filters=${encodeURIComponent(
        JSON.stringify([
          ["status", "=", "Completed"],
          ...callFilters
        ])
      )}&fields=${encodeURIComponent(
        JSON.stringify(["name"])
      )}`
    );

    const connectedData =
      await connectedRes.json();

    connectedCalls.value =
      connectedData.data?.length || 0;

    console.log(
      "Connected Calls:",
      connectedData.data
    );

    /* =========================
       NEW LEADS
    ========================= */

    const leadFilters = [
      ["status", "=", "New"],
      ...dateFilters
    ];

    const leadRes = await fetch(
      `/api/resource/CRM Lead?filters=${encodeURIComponent(
        JSON.stringify(leadFilters)
      )}&fields=${encodeURIComponent(
        JSON.stringify([
          "name",
          "first_name",
          "status",
          "modified",
          "owner"
        ])
      )}`
    );

    const leadData = await leadRes.json();

    leads.value = leadData.data || [];

    newLeads.value =
      leads.value.length;

    /* =========================
       CONVERTED LEADS
    ========================= */

    const convertedFilters = [
      ["status", "=", "Converted"],
      ...dateFilters
    ];

    const convertedRes = await fetch(
      `/api/resource/CRM Lead?filters=${encodeURIComponent(
        JSON.stringify(convertedFilters)
      )}&fields=${encodeURIComponent(
        JSON.stringify([
          "name",
          "status"
        ])
      )}`
    );

    const convertedData =
      await convertedRes.json();

    convertedLeads.value =
      convertedData.data?.length || 0;

    /* =========================
       ALL DEALS API
    ========================= */

    /* =========================
   ALL DEALS API
========================= */

    const dealFilters = {};

    // FROM DATE
    if (fromDate.value) {
      dealFilters.modified = [
        ">=",
        fromDate.value
      ];
    }

    // TO DATE
    if (toDate.value) {
      dealFilters.modified = [
        "between",
        [
          fromDate.value,
          toDate.value + " 23:59:59"
        ]
      ];
    }

    const dealPayload = {
      doctype: "CRM Deal",
      filters: dealFilters,
      order_by: "modified desc",
      default_filters: {},
      column_field: "status",
      columns: "",
      kanban_columns: "",
      kanban_fields: "",
      page_length: 100,
      page_length_count: 100,
      rows: "",
      title_field: "",
      view: {
        custom_view_name: "",
        view_type: "list",
        group_by_field: "owner"
      }
    };

    const dealRes = await fetch(
      "/api/method/crm.api.doc.get_data",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(dealPayload)
      }
    );

    const dealData = await dealRes.json();

    console.log(
      "Deals Response:",
      dealData
    );

    deals.value =
      dealData.message?.data || [];

    totalDeals.value =
      deals.value.length;

    console.log(
      "All Deals:",
      deals.value
    );

  } catch (error) {

    console.error(
      "Dashboard API Error:",
      error
    );

  }
  /* =========================
   CALL ACTIVITY CHART
========================= */

  const activityFilters = [];

  // FROM DATE
  if (fromDate.value) {

    activityFilters.push([
      "modified",
      ">=",
      fromDate.value
    ]);

  }

  // TO DATE
  if (toDate.value) {

    activityFilters.push([
      "modified",
      "<=",
      toDate.value + " 23:59:59"
    ]);

  }

  const activityRes = await fetch(
    `/api/resource/CRM Call Log?filters=${encodeURIComponent(
      JSON.stringify(activityFilters)
    )}&fields=${encodeURIComponent(
      JSON.stringify([
        "name",
        "modified"
      ])
    )}`
  );

  const activityData =
    await activityRes.json();

  const calls =
    activityData.data || [];

  /* =========================
     GROUP BY HOUR
  ========================= */

  const hourMap = {
    "9AM": 0,
    "10AM": 0,
    "11AM": 0,
    "12PM": 0,
    "1PM": 0,
    "2PM": 0,
    "3PM": 0,
    "4PM": 0,
    "5PM": 0,
    "6PM": 0
  };

  calls.forEach(call => {

    const date =
      new Date(call.modified);

    const hour =
      date.getHours();

    if (hour === 9) hourMap["9AM"]++;
    else if (hour === 10) hourMap["10AM"]++;
    else if (hour === 11) hourMap["11AM"]++;
    else if (hour === 12) hourMap["12PM"]++;
    else if (hour === 13) hourMap["1PM"]++;
    else if (hour === 14) hourMap["2PM"]++;
    else if (hour === 15) hourMap["3PM"]++;
    else if (hour === 16) hourMap["4PM"]++;
    else if (hour === 17) hourMap["5PM"]++;
    else if (hour === 18) hourMap["6PM"]++;

  });

  /* =========================
     UPDATE CHART
  ========================= */

  lineSeries.value = [
    {
      name: "Calls",
      data: Object.values(hourMap)
    }
  ];

  lineOptions.value = {
    ...lineOptions.value,
    xaxis: {
      categories: Object.keys(hourMap)
    }
  };

  console.log(
    "Call Activity:",
    lineSeries.value
  );
  /* =========================
     AGENT PERFORMANCE
  ========================= */

  const agentFilters = [];

  // FROM DATE
  if (fromDate.value) {

    agentFilters.push([
      "modified",
      ">=",
      fromDate.value
    ]);

  }

  // TO DATE
  if (toDate.value) {

    agentFilters.push([
      "modified",
      "<=",
      toDate.value + " 23:59:59"
    ]);

  }

  const agentRes = await fetch(
    `/api/resource/CRM Call Log?filters=${encodeURIComponent(
      JSON.stringify(agentFilters)
    )}&fields=${encodeURIComponent(
      JSON.stringify([
        "name",
        "owner",
        "status"
      ])
    )}`
  );

  const agentData =
    await agentRes.json();

  const callLogs =
    agentData.data || [];

  /* =========================
     GROUP BY AGENT
  ========================= */

  const agentMap = {};

  callLogs.forEach(call => {

    const agent =
      call.owner || "Unknown";

    if (!agentMap[agent]) {

      agentMap[agent] = {
        name: agent,
        calls: 0,
        conv: 0
      };

    }

    /* TOTAL CALLS */
    agentMap[agent].calls++;

    /* COMPLETED CALLS */
    if (call.status === "Completed") {
      agentMap[agent].conv++;
    }

  });

  /* =========================
     CONVERSION RATE
  ========================= */

  agents.value =
    Object.values(agentMap).map(agent => {

      const rate =
        agent.calls > 0
          ? (
            (agent.conv / agent.calls) * 100
          ).toFixed(1)
          : 0;

      return {
        ...agent,
        rate: `${rate}%`
      };

    });

  console.log(
    "Agent Performance:",
    agents.value
  );
};

/* =========================
   PAGE LOAD
========================= */
onMounted(() => {

  const today =
    new Date()
      .toISOString()
      .split("T")[0];

  fromDate.value = today;
  toDate.value = today;

  fetchDashboardData();

});

/* =========================
   LINE CHART
========================= */
const lineSeries = ref([
  {
    name: "Calls",
    data: []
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
const pieSeries = ref([
  0,
  0,
  0,
  0
]);

const pieOptions = ref({

  labels: [
    "Completed",
    "No Answer",
    "Busy",
    "Failed"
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
  @apply text-white p-4 rounded-lg text-sm shadow-sm;
}

.card h2 {
  @apply text-2xl font-bold mt-2;
}

.box {
  @apply bg-white p-4 rounded-lg shadow-sm;
}

.title {
  @apply text-sm font-semibold text-gray-700;
}

.task {
  @apply flex justify-between items-center border rounded-md px-3 py-2;
}

.tag {
  @apply text-xs px-2 py-1 rounded;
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

.funnel {
  @apply text-white text-xs py-3 text-center font-medium;
}

.f1 {
  width: 100%;
  background: #3b82f6;
  clip-path: polygon(0 0,
      100% 0,
      90% 100%,
      10% 100%);
}

.f2 {
  width: 85%;
  background: #10b981;
  clip-path: polygon(5% 0,
      95% 0,
      85% 100%,
      15% 100%);
}

.f3 {
  width: 70%;
  background: #f59e0b;
  clip-path: polygon(10% 0,
      90% 0,
      80% 100%,
      20% 100%);
}

.f4 {
  width: 55%;
  background: #8b5cf6;
  clip-path: polygon(15% 0,
      85% 0,
      75% 100%,
      25% 100%);
}
</style>