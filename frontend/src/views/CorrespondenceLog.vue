<template>
    <div class="mt-8">
        <h4 class="text-xl font-semibold mb-4">
            Correspondence Log for {{ contact.name }}
        </h4>

        <div
            v-if="contact.correspondence && contact.correspondence.length"
            class="space-y-4"
        >
            <div
                v-for="log in contact.correspondence"
                :key="log.id"
                class="bg-white p-4 shadow-sm rounded-lg border-l-4"
                :class="
                    log.type === 'EMAIL'
                        ? 'border-blue-400'
                        : log.type === 'CALL'
                          ? 'border-green-400'
                          : 'border-purple-400'
                "
            >
                <div class="flex justify-between items-center">
                    <span class="font-medium text-sm text-gray-700">
                        {{ log.type }} -
                        {{ new Date(log.date).toLocaleString() }}
                    </span>
                </div>
                <p class="mt-2 text-gray-600 text-sm whitespace-pre-wrap">
                    {{ log.details }}
                </p>
            </div>
        </div>
        <p v-else class="text-gray-500 italic text-sm">
            No correspondence logged yet.
        </p>

        <button
            @click="showAddForm = !showAddForm"
            class="mt-4 text-sm font-medium text-blue-600 hover:text-blue-800"
        >
            {{ showAddForm ? "Hide Form" : "+ Log New Correspondence" }}
        </button>

        <div
            v-if="showAddForm"
            class="mt-4 p-4 bg-gray-100 rounded-lg shadow-inner"
        >
            <h5 class="text-md font-medium mb-3">Log Interaction</h5>
            <form @submit.prevent="addLog">
                <div class="mb-3">
                    <label class="block text-sm font-medium text-gray-700"
                        >Type</label
                    >
                    <select
                        v-model="newLog.type"
                        class="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 sm:text-sm"
                    >
                        <option value="CALL">Phone Call</option>
                        <option value="EMAIL">Email</option>
                        <option value="MEETING">Meeting</option>
                    </select>
                </div>
                <div class="mb-3">
                    <label class="block text-sm font-medium text-gray-700"
                        >Details</label
                    >
                    <textarea
                        v-model="newLog.details"
                        rows="3"
                        required
                        class="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 sm:text-sm"
                    ></textarea>
                </div>
                <button
                    type="submit"
                    class="inline-flex justify-center py-2 px-4 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-green-600 hover:bg-green-700"
                >
                    Save Log
                </button>
            </form>
        </div>
    </div>
</template>

<script setup>
import { ref, defineProps, defineEmits } from "vue";
import api from "../api";

const props = defineProps({
    contact: {
        type: Object,
        required: true,
    },
});

const emit = defineEmits(["logAdded"]);

const showAddForm = ref(false);
const newLog = ref({
    type: "CALL", // Default type
    details: "",
});

const addLog = async () => {
    try {
        const payload = {
            ...newLog.value,
            contact: props.contact.id, // Link log to the current contact
        };

        await api.post("correspondence/", payload);

        // Notify the parent component to refresh the data
        emit("logAdded");

        // Reset form and hide
        newLog.value = { type: "CALL", details: "" };
        showAddForm.value = false;
    } catch (error) {
        console.error("Error logging correspondence:", error);
        alert("Failed to save correspondence log.");
    }
};
</script>
