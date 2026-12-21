<script setup lang="ts">
import { screenLinks, type DashboardProps } from '@proxmotion/theme-sdk';
import Dashboard from '@default/pages/admin/Dashboard.vue';

defineOptions({
    layout: {
        breadcrumbs: [{ title: 'Admin', href: screenLinks.dashboard() }],
    },
});
const props = defineProps<DashboardProps>();
</script>

<template>
    <div class="material-dashboard flex flex-1 flex-col">
        <Dashboard v-bind="props" />
    </div>
</template>
