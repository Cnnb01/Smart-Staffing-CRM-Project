<template>
    <div class="min-h-screen bg-gray-50 p-6">
        <button
            @click="$router.back()"
            class="mb-6 text-gray-500 hover:text-gray-900 flex items-center"
        >
            &larr; Back to Dashboard
        </button>

        <div v-if="loading" class="text-center py-10">Loading...</div>

        <div v-else class="max-w-7xl mx-auto space-y-6">
            <div
                class="bg-white shadow rounded-lg p-6 border-l-4 border-blue-500"
            >
                <h1 class="text-3xl font-bold text-gray-900">
                    {{ lead.first_name }} {{ lead.last_name }}
                </h1>
                <p class="text-gray-500 mt-1">
                    Status: <span class="font-semibold">{{ lead.status }}</span>
                </p>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <div class="bg-white shadow rounded-lg p-6">
                    <div class="flex justify-between items-center mb-4">
                        <h2 class="text-xl font-bold text-gray-800">
                            Contacts
                        </h2>
                        <button
                            @click="showContactModal = true"
                            class="text-sm text-blue-600 hover:underline"
                        >
                            + Add Contact
                        </button>
                    </div>
                    <div
                        v-if="lead.contacts && lead.contacts.length > 0"
                        class="space-y-3"
                    >
                        <div
                            v-for="contact in lead.contacts"
                            :key="contact.id"
                            class="p-3 bg-gray-50 rounded border border-gray-100"
                        >
                            <p class="font-semibold">{{ contact.name }}</p>
                            <p class="text-sm text-gray-600">
                                {{ contact.email }} • {{ contact.phone }}
                            </p>

                            <CorrespondenceLog
                                :contact="contact"
                                @logAdded="fetchLead"
                            />
                        </div>
                    </div>
                </div>

                <div class="bg-white shadow rounded-lg p-6">
                    <h2 class="text-xl font-bold text-gray-800 mb-4">
                        Audit History
                    </h2>
                    <div v-if="auditLogs.length > 0" class="space-y-3">
                        <div
                            v-for="log in auditLogs"
                            :key="log.id"
                            class="p-3 bg-gray-50 rounded border border-gray-100"
                        >
                            <p class="text-sm font-semibold">
                                {{ log.action }} by {{ log.user }}
                            </p>
                            <p class="text-xs text-gray-500">
                                {{ new Date(log.timestamp).toLocaleString() }}
                            </p>
                            <p
                                v-if="log.changes"
                                class="text-xs text-red-700 mt-1"
                            >
                                Changed: {{ JSON.stringify(log.changes) }}
                            </p>
                        </div>
                    </div>
                    <p v-else class="text-gray-400 italic">
                        No audit history recorded.
                    </p>
                </div>

                <div class="bg-white shadow rounded-lg p-6">
                    <div class="flex justify-between items-center mb-4">
                        <h2 class="text-xl font-bold text-gray-800">
                            Notes & History
                        </h2>
                        <button
                            @click="showNoteModal = true"
                            class="text-sm text-blue-600 hover:underline"
                        >
                            + Add Note
                        </button>
                    </div>
                    <div
                        v-if="lead.notes && lead.notes.length > 0"
                        class="space-y-3"
                    >
                        <div
                            v-for="note in lead.notes"
                            :key="note.id"
                            class="p-3 bg-yellow-50 rounded border border-yellow-100"
                        >
                            <p class="text-gray-800">{{ note.content }}</p>
                            <p class="text-xs text-gray-400 mt-2">
                                {{ new Date(note.created_at).toLocaleString() }}
                            </p>
                        </div>
                    </div>
                    <p v-else class="text-gray-400 italic">
                        No notes added yet.
                    </p>
                </div>
            </div>
        </div>

        <div v-if="showContactModal" class="fixed inset-0 z-10 overflow-y-auto">
            <div
                class="flex items-center justify-center min-h-screen px-4 pt-4 pb-20 text-center sm:block sm:p-0"
            >
                <div
                    class="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity"
                    @click="showContactModal = false"
                ></div>
                <div
                    class="inline-block align-bottom bg-white rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full p-6"
                >
                    <h3 class="text-lg font-medium text-gray-900 mb-4">
                        Add Contact
                    </h3>
                    <div class="space-y-4">
                        <input
                            v-model="newContact.name"
                            placeholder="Name"
                            class="w-full border p-2 rounded"
                        />
                        <input
                            v-model="newContact.email"
                            placeholder="Email"
                            class="w-full border p-2 rounded"
                        />
                        <input
                            v-model="newContact.phone"
                            placeholder="Phone"
                            class="w-full border p-2 rounded"
                        />
                    </div>
                    <div class="mt-5 sm:flex sm:flex-row-reverse">
                        <button
                            @click="addContact"
                            class="w-full inline-flex justify-center rounded-md border border-transparent shadow-sm px-4 py-2 bg-blue-600 text-base font-medium text-white hover:bg-blue-700 sm:ml-3 sm:w-auto sm:text-sm"
                        >
                            Save
                        </button>
                        <button
                            @click="showContactModal = false"
                            class="mt-3 w-full inline-flex justify-center rounded-md border border-gray-300 shadow-sm px-4 py-2 bg-white text-base font-medium text-gray-700 hover:bg-gray-50 sm:mt-0 sm:ml-3 sm:w-auto sm:text-sm"
                        >
                            Cancel
                        </button>
                    </div>
                </div>
            </div>
        </div>

        <div v-if="showNoteModal" class="fixed inset-0 z-10 overflow-y-auto">
            <div
                class="flex items-center justify-center min-h-screen px-4 pt-4 pb-20 text-center sm:block sm:p-0"
            >
                <div
                    class="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity"
                    @click="showNoteModal = false"
                ></div>
                <div
                    class="inline-block align-bottom bg-white rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full p-6"
                >
                    <h3 class="text-lg font-medium text-gray-900 mb-4">
                        Add Note
                    </h3>
                    <textarea
                        v-model="newNote.content"
                        placeholder="Type your note here..."
                        rows="3"
                        class="w-full border p-2 rounded"
                    ></textarea>
                    <div class="mt-5 sm:flex sm:flex-row-reverse">
                        <button
                            @click="addNote"
                            class="w-full inline-flex justify-center rounded-md border border-transparent shadow-sm px-4 py-2 bg-blue-600 text-base font-medium text-white hover:bg-blue-700 sm:ml-3 sm:w-auto sm:text-sm"
                        >
                            Save Note
                        </button>
                        <button
                            @click="showNoteModal = false"
                            class="mt-3 w-full inline-flex justify-center rounded-md border border-gray-300 shadow-sm px-4 py-2 bg-white text-base font-medium text-gray-700 hover:bg-gray-50 sm:mt-0 sm:ml-3 sm:w-auto sm:text-sm"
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
import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";
import api from "../api";
import CorrespondenceLog from "./CorrespondenceLog.vue";

const route = useRoute();
const lead = ref({});
const loading = ref(true);
const auditLogs = ref([]);

const showContactModal = ref(false);
const showNoteModal = ref(false);

const newContact = ref({ name: "", email: "", phone: "" });
const newNote = ref({ content: "" });

const fetchLead = async () => {
    try {
        const response = await api.get(`leads/${route.params.id}/`);
        lead.value = response.data;
        await fetchAuditLogs(route.params.id);
    } catch (error) {
        console.error("Error fetching lead:", error);
    } finally {
        loading.value = false;
    }
};

const fetchAuditLogs = async (leadId) => {
    try {
        // Fetch logs and filter them by the specific object (Lead) and its ID.
        // We filter by content_type (Lead) and object_id (Lead ID).
        const leadContentTypeId = 8; // NOTE: You must determine the correct ContentType ID for Lead,
        // which usually needs a separate API call or hardcoded value.
        // For now, assume we'll use a direct filter on the object ID.

        // The simplest, most direct filter: just get all AuditLogs.
        // For production, this should filter by lead ID.
        const response = await api.get(`audit-logs/`);
        auditLogs.value = response.data;
        // Manual filtering in frontend (safer until backend filter is refined):
        auditLogs.value = response.data.filter(
            (log) =>
                log.content_object_type === "Lead" &&
                log.object_id === Number(leadId),
        );
    } catch (error) {
        console.error("Error fetching audit logs:", error);
    }
};

const addContact = async () => {
    try {
        await api.post("contacts/", {
            ...newContact.value,
            lead: route.params.id,
        });
        showContactModal.value = false;
        newContact.value = { name: "", email: "", phone: "" }; // Reset
        await fetchLead(); // Refresh UI
    } catch (error) {
        console.error("Error adding contact:", error);
        alert("Failed to add contact");
    }
};

const addNote = async () => {
    try {
        await api.post("notes/", {
            content: newNote.value.content,
            lead: route.params.id,
        });
        showNoteModal.value = false;
        newNote.value = { content: "" }; // Reset
        await fetchLead(); // Refresh UI
    } catch (error) {
        console.error("Error adding note:", error);
        alert("Failed to add note");
    }
};

onMounted(() => {
    fetchLead();
});
</script>
