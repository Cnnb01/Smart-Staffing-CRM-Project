<template>
    <div class="min-h-screen bg-gray-50 border-10">
        <nav class="bg-white shadow-sm">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div class="flex justify-between h-16">
                    <div class="flex items-center">
                        <h1 class="text-2xl font-bold text-blue-600">
                            Smart Staffing CRM
                        </h1>
                    </div>
                    <div class="flex items-center">
                        <button
                            @click="logout"
                            class="text-gray-600 hover:text-gray-900 font-medium"
                        >
                            Logout
                        </button>
                    </div>
                </div>
            </div>
        </nav>

        <main class="max-w-7xl mx-auto py-10 px-4 sm:px-6 lg:px-8">
            <div class="md:flex md:items-center md:justify-between mb-8">
                <div class="flex-1 min-w-0">
                    <h2
                        class="text-2xl font-bold leading-7 text-gray-900 sm:text-3xl sm:truncate"
                    >
                        Leads Management
                    </h2>
                </div>
                <div class="mt-4 flex md:mt-0 md:ml-4">
                    <button
                        @click="startCreate"
                        class="ml-3 inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700 focus:outline-none"
                    >
                        + Add New Lead
                    </button>
                </div>
            </div>

            <div v-if="loading" class="text-center py-10">
                <p class="text-gray-500 text-lg">Loading leads...</p>
            </div>

            <div
                v-else-if="leads.length === 0"
                class="text-center py-20 bg-white rounded-lg shadow"
            >
                <h3 class="mt-2 text-sm font-medium text-gray-900">
                    No leads found
                </h3>
                <p class="mt-1 text-sm text-gray-500">
                    Get started by creating a new lead.
                </p>
            </div>

            <div
                v-else
                class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3"
            >
                <div
                    v-for="lead in leads"
                    :key="lead.id"
                    class="bg-white overflow-hidden shadow rounded-lg hover:shadow-md transition-shadow duration-300"
                >
                    <div class="px-4 py-5 sm:p-6">
                        <div class="flex items-center justify-between">
                            <h3
                                class="text-lg leading-6 font-medium text-gray-900"
                            >
                                {{ lead.first_name }} {{ lead.last_name }}
                            </h3>
                            <span
                                :class="statusColor(lead.status)"
                                class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full"
                            >
                                {{ lead.status }}
                            </span>
                        </div>
                        <p class="mt-2 text-sm text-gray-500">
                            Created on:
                            {{ new Date(lead.created_at).toLocaleDateString() }}
                        </p>
                        <p class="mt-1 text-sm text-gray-500">
                            Owner: {{ lead.owner }}
                        </p>
                        <div class="mt-4 space-x-4">
                            <router-link
                                :to="{
                                    name: 'lead-detail',
                                    params: { id: lead.id },
                                }"
                                class="text-blue-600 hover:text-blue-900 text-sm font-medium"
                            >
                                View Details &rarr;
                            </router-link>

                            <button
                                @click="startEdit(lead)"
                                class="text-yellow-600 hover:text-yellow-900 text-sm font-medium"
                            >
                                Edit
                            </button>

                            <button
                                @click="deleteLead(lead.id)"
                                class="text-red-600 hover:text-red-900 text-sm font-medium"
                            >
                                Delete
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </main>

        <div
            v-if="showModal"
            class="fixed z-10 inset-0 overflow-y-auto"
            aria-labelledby="modal-title"
            role="dialog"
            aria-modal="true"
        >
            <div
                class="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0"
            >
                <div
                    class="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity"
                    @click="closeModal"
                ></div>

                <span
                    class="hidden sm:inline-block sm:align-middle sm:h-screen"
                    aria-hidden="true"
                    >&#8203;</span
                >

                <div
                    class="inline-block align-bottom bg-white rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full"
                >
                    <div class="bg-white px-4 pt-5 pb-4 sm:p-6 sm:pb-4">
                        <h3
                            class="text-lg leading-6 font-medium text-gray-900"
                            id="modal-title"
                        >
                            <!-- Add New Lead -->
                            {{ isEditMode ? "Edit Lead" : "Add New Lead" }}
                        </h3>
                        <div class="mt-4 space-y-4">
                            <div>
                                <label
                                    class="block text-sm font-medium text-gray-700"
                                    >First Name</label
                                >
                                <input
                                    v-model="newLead.first_name"
                                    type="text"
                                    class="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:ring-blue-500 focus:border-blue-500 sm:text-sm"
                                />
                            </div>
                            <div>
                                <label
                                    class="block text-sm font-medium text-gray-700"
                                    >Last Name</label
                                >
                                <input
                                    v-model="newLead.last_name"
                                    type="text"
                                    class="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:ring-blue-500 focus:border-blue-500 sm:text-sm"
                                />
                            </div>
                            <div>
                                <label
                                    class="block text-sm font-medium text-gray-700"
                                    >Status</label
                                >
                                <select
                                    v-model="newLead.status"
                                    class="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:ring-blue-500 focus:border-blue-500 sm:text-sm"
                                >
                                    <option value="NEW">New</option>
                                    <option value="CONTACTED">Contacted</option>
                                    <option value="CLOSED">Closed</option>
                                </select>
                            </div>
                        </div>
                    </div>
                    <div
                        class="bg-gray-50 px-4 py-3 sm:px-6 sm:flex sm:flex-row-reverse"
                    >
                        <button
                            @click="saveLead"
                            type="button"
                            class="w-full inline-flex justify-center rounded-md border border-transparent shadow-sm px-4 py-2 bg-blue-600 text-base font-medium text-white hover:bg-blue-700 focus:outline-none sm:ml-3 sm:w-auto sm:text-sm"
                        >
                            {{ isEditMode ? "Save Changes" : "Save Lead" }}
                        </button>
                        <button
                            @click="closeModal"
                            type="button"
                            class="mt-3 w-full inline-flex justify-center rounded-md border border-gray-300 shadow-sm px-4 py-2 bg-white text-base font-medium text-gray-700 hover:bg-gray-50 focus:outline-none sm:mt-0 sm:ml-3 sm:w-auto sm:text-sm"
                        >
                            Cancel
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import { useAuthStore } from "../stores/auth";
import api from "../api";

const authStore = useAuthStore();
const leads = ref([]);
const loading = ref(true);
const showModal = ref(false);

// New state for tracking the current lead being edited
const currentLead = ref(null);

const newLead = ref({
    first_name: "",
    last_name: "",
    status: "NEW",
});

// Computed property to check if we are in edit mode
const isEditMode = computed(() => !!currentLead.value);

// Function to reset and close the modal
const closeModal = () => {
    showModal.value = false;
    currentLead.value = null; // Clear edit context
    newLead.value = { first_name: "", last_name: "", status: "NEW" }; // Reset form
};

// Function to start a new creation flow
const startCreate = () => {
    currentLead.value = null;
    newLead.value = { first_name: "", last_name: "", status: "NEW" };
    showModal.value = true;
};

// Function to start the edit flow
const startEdit = (lead) => {
    // Set the current lead and load its data into the form
    currentLead.value = { ...lead };
    newLead.value = {
        first_name: lead.first_name,
        last_name: lead.last_name,
        status: lead.status,
    };
    showModal.value = true;
};

// Fetch leads on page load
onMounted(async () => {
    await fetchLeads();
});

const fetchLeads = async () => {
    try {
        const response = await api.get("leads/");
        leads.value = response.data;
    } catch (error) {
        console.error("Error fetching leads:", error);
    } finally {
        loading.value = false;
    }
};

const createLead = async () => {
    try {
        await api.post("leads/", newLead.value);

        closeModal();
        await fetchLeads(); // Refresh list
    } catch (error) {
        console.error("Error creating lead:", error);
        alert("Failed to create lead. Check console for details.");
    }
};

// --- NEW FUNCTION: Update Lead ---
const updateLead = async () => {
    try {
        const url = `leads/${currentLead.value.id}/`;
        // Use PATCH to update only the fields that have changed
        await api.patch(url, newLead.value);

        closeModal();
        await fetchLeads(); // Refresh list to show changes
    } catch (error) {
        console.error("Error updating lead:", error);
        alert("Failed to update lead. Check console for details.");
    }
};

// --- NEW FUNCTION: Combined Save/Update Handler ---
const saveLead = async () => {
    if (isEditMode.value) {
        await updateLead();
    } else {
        await createLead();
    }
};

const deleteLead = async (id) => {
    if (!confirm("Are you sure you want to delete this lead?")) return;

    try {
        await api.delete(`leads/${id}/`);
        // Remove it from the list immediately
        leads.value = leads.value.filter((l) => l.id !== id);
    } catch (error) {
        console.error("Delete failed", error);
        alert("You do not have permission to delete this lead.");
    }
};

const logout = () => {
    authStore.logout();
};

const statusColor = (status) => {
    switch (status) {
        case "NEW":
            return "bg-green-100 text-green-800";
        case "CONTACTED":
            return "bg-yellow-100 text-yellow-800";
        case "CLOSED":
            return "bg-gray-100 text-gray-800";
        default:
            return "bg-gray-100 text-gray-800";
    }
};
</script>
