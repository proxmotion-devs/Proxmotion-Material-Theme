<script setup lang="ts">
import AuthSimpleLayout from '@default/layouts/auth/AuthSimpleLayout.vue';

defineProps<{ title?: string; description?: string }>();
</script>

<template>
    <div class="material-auth">
        <AuthSimpleLayout :title="title" :description="description">
            <slot />
        </AuthSimpleLayout>
    </div>
</template>
