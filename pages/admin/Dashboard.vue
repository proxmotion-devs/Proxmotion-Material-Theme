<script setup lang="ts">
import { Head, Link } from '@inertiajs/vue3';
import {
    Server,
    CirclePause,
    Loader,
    TriangleAlert,
    ChevronRight,
    CircleCheck,
    CircleDashed,
} from '@lucide/vue';

import SetupSteps from '@/components/admin/SetupSteps.vue';
import StatusBadge from '@/components/admin/StatusBadge.vue';
import Heading from '@/components/Heading.vue';
import { formatUsageValue } from '@/lib/format';
import { TASK_TYPE_LABELS } from '@/lib/taskTypes';
import { dashboard } from '@/routes/admin';

import { show as showReport } from '@/routes/admin/reports';
import { show as showServer } from '@/routes/admin/servers';
import type { Props } from '@/screens/admin/Dashboard';
import { useDashboard } from '@/screens/admin/Dashboard';

defineOptions({
    layout: { breadcrumbs: [{ title: 'Admin', href: dashboard() }] },
});

const icons = [Server, CircleCheck, CirclePause, Loader, TriangleAlert];
const props = defineProps<Props>();
const {
    formatDateTime,
    attention,
    checkable,
    setupTotal,
    setupDone,
    hasDanger,
    serverStats,
    inventory,
    severityText,
} = useDashboard(props);
</script>

<template>
    <Head title="Admin" />

    <div class="material-dashboard flex h-full flex-1 flex-col gap-6 p-4">
        <Heading
            title="Admin dashboard"
            description="Overview of the infrastructure connected to the panel."
        />

        <!-- Until the panel is set up, what to do next comes before any figure. -->
        <section
            v-if="setupDone < setupTotal"
            class="flex flex-col gap-3 rounded-xl border p-4"
            aria-labelledby="setup-heading"
            data-test="setup"
        >
            <header class="flex flex-col gap-1">
                <h2 id="setup-heading" class="font-medium">
                    {{ $t('Set up the panel') }}
                </h2>
                <p class="text-sm text-muted-foreground">
                    {{
                        $t(
                            ':done of :total steps done. Each step opens its page; Help explains them.',
                            {
                                done: String(setupDone),
                                total: String(setupTotal),
                            },
                        )
                    }}
                </p>
            </header>
            <SetupSteps :setup="setup" mark-next />
        </section>

        <nav
            class="material-metrics grid grid-cols-2 gap-3 lg:grid-cols-5"
            :aria-label="$t('Servers')"
            data-test="server-stats"
        >
            <Link
                v-for="(stat, index) in serverStats"
                :key="stat.label"
                :href="stat.href"
                class="material-metric flex flex-col gap-1 p-4 transition-colors outline-none hover:bg-muted/40 focus-visible:ring-[3px] focus-visible:ring-ring/50 focus-visible:ring-inset"
                :class="{ 'col-span-2 lg:col-span-1': index === 0 }"
            >
                <component
                    :is="icons[index]"
                    class="material-icon"
                    aria-hidden="true"
                /><span class="text-sm text-muted-foreground">
                    {{ $t(stat.label) }}
                </span>
                <span
                    class="text-2xl font-semibold tabular-nums"
                    :class="{ 'text-status-danger-text': stat.danger }"
                >
                    {{ stat.value }}
                </span>
            </Link>
        </nav>
        <div class="grid items-start gap-6 lg:grid-cols-3">
            <section
                class="flex flex-col overflow-hidden rounded-xl border lg:col-span-2"
                :class="{
                    'border-status-warning-border':
                        attention.length > 0 && !hasDanger,
                    'border-destructive/40': hasDanger,
                }"
                data-test="attention"
            >
                <header class="px-4 pt-4 pb-3">
                    <Heading
                        variant="small"
                        title="Needs attention"
                        description="Problems the panel found in Proxmox, in tasks and in usage."
                    />
                </header>

                <!-- Nothing connected yet: nothing was checked, so nothing is reported as fine. -->
                <div
                    v-if="attention.length === 0 && !checkable"
                    class="flex items-start gap-3 border-t px-4 py-4 text-sm"
                    data-test="attention-unchecked"
                >
                    <CircleDashed
                        class="mt-0.5 size-4 shrink-0 text-muted-foreground"
                        aria-hidden="true"
                    />
                    <div>
                        <p class="font-medium">
                            {{ $t('Nothing to check yet') }}
                        </p>
                        <p class="text-muted-foreground">
                            {{
                                stats.clusters === 0
                                    ? $t(
                                          'No Proxmox cluster is connected. Once one is, its nodes, storage and tasks are checked here.',
                                      )
                                    : $t(
                                          'The connected clusters have no nodes yet. They are read at the next sync of each cluster.',
                                      )
                            }}
                        </p>
                    </div>
                </div>

                <div
                    v-else-if="attention.length === 0"
                    class="flex items-start gap-3 border-t px-4 py-4 text-sm"
                    data-test="attention-clear"
                >
                    <CircleCheck
                        class="mt-0.5 size-4 shrink-0 text-status-success-foreground"
                        aria-hidden="true"
                    />
                    <div>
                        <p class="font-medium">
                            {{ $t('Nothing needs attention') }}
                        </p>
                        <p class="text-muted-foreground">
                            {{
                                $t(
                                    'Clusters sync, nodes are online, storage is healthy, and no task failed in the last 24 hours.',
                                )
                            }}
                        </p>
                    </div>
                </div>

                <ul v-else class="flex flex-col divide-y border-t">
                    <li
                        v-for="item in attention"
                        :key="item.key"
                        :data-test="`attention-${item.key}`"
                    >
                        <component
                            :is="item.href ? Link : 'div'"
                            :href="item.href"
                            class="flex items-center gap-3 px-4 py-3 text-sm outline-none"
                            :class="
                                item.href
                                    ? 'transition-colors hover:bg-muted/40 focus-visible:ring-[3px] focus-visible:ring-ring/50 focus-visible:ring-inset'
                                    : ''
                            "
                        >
                            <component
                                :is="item.icon"
                                class="size-4 shrink-0"
                                :class="severityText[item.severity]"
                                aria-hidden="true"
                            />
                            <span class="flex-1 font-medium">
                                {{ $t(item.label) }}
                            </span>
                            <span class="font-semibold tabular-nums">
                                {{ item.count }}
                            </span>
                            <ChevronRight
                                v-if="item.href"
                                class="size-4 shrink-0 text-muted-foreground"
                                aria-hidden="true"
                            />
                        </component>

                        <ul
                            v-if="item.key === 'failed-tasks'"
                            class="flex flex-col gap-2 pr-4 pb-3 pl-11 text-sm"
                            data-test="failed-tasks"
                        >
                            <li
                                v-for="task in failedTasks"
                                :key="task.uuid"
                                class="flex flex-col gap-0.5"
                            >
                                <div
                                    class="flex flex-wrap items-baseline gap-x-2"
                                >
                                    <Link
                                        :href="showServer(task.server.uuid)"
                                        class="font-medium underline-offset-4 hover:underline"
                                        >{{ task.server.hostname }}</Link
                                    >
                                    <span class="text-muted-foreground">
                                        {{ $t(TASK_TYPE_LABELS[task.type]) }}
                                        <template v-if="task.finished_at">
                                            ·
                                            {{
                                                formatDateTime(task.finished_at)
                                            }}
                                        </template>
                                    </span>
                                </div>
                                <p
                                    v-if="task.error"
                                    class="line-clamp-2 text-xs text-muted-foreground"
                                >
                                    {{ task.error }}
                                </p>
                            </li>
                            <li
                                v-if="failedTaskCount > failedTasks.length"
                                class="text-xs text-muted-foreground"
                            >
                                <!-- The rest are listed with their errors in the operations report. -->
                                <Link
                                    :href="
                                        showReport('operations', {
                                            query: { days: 7 },
                                        })
                                    "
                                    class="underline-offset-4 hover:text-foreground hover:underline"
                                    data-test="failed-tasks-more"
                                    >{{
                                        $t(
                                            'And :count more in the operations report.',
                                            {
                                                count: String(
                                                    failedTaskCount -
                                                        failedTasks.length,
                                                ),
                                            },
                                        )
                                    }}</Link
                                >
                            </li>
                        </ul>

                        <ul
                            v-if="item.key === 'usage'"
                            class="flex flex-col gap-2 pr-4 pb-3 pl-11 text-sm"
                            data-test="usage-violations"
                        >
                            <li
                                v-for="violation in usageViolations"
                                :key="violation.id"
                                class="flex flex-wrap items-center justify-between gap-2"
                            >
                                <Link
                                    :href="showServer(violation.server.uuid)"
                                    class="font-medium underline-offset-4 hover:underline"
                                    >{{ violation.server.hostname }}</Link
                                >
                                <span class="text-muted-foreground">
                                    {{ $t(violation.label) }}:
                                    {{
                                        formatUsageValue(
                                            violation.unit,
                                            violation.value,
                                        )
                                    }}
                                    /
                                    {{
                                        formatUsageValue(
                                            violation.unit,
                                            violation.threshold,
                                        )
                                    }}
                                    ·
                                    {{ formatDateTime(violation.started_at) }}
                                </span>
                                <StatusBadge
                                    v-if="
                                        violation.acted_at &&
                                        violation.action === 'suspend'
                                    "
                                    tone="warning"
                                    label="Suspended"
                                />
                                <StatusBadge
                                    v-else-if="
                                        violation.acted_at &&
                                        violation.action === 'stop'
                                    "
                                    tone="warning"
                                    label="Stopped"
                                />
                                <StatusBadge
                                    v-else
                                    tone="neutral"
                                    label="Recorded only"
                                />
                            </li>
                            <li
                                v-if="
                                    usageViolationCount > usageViolations.length
                                "
                                class="text-xs text-muted-foreground"
                            >
                                <!-- The traffic report lists the period's violations. -->
                                <Link
                                    :href="showReport('traffic')"
                                    class="underline-offset-4 hover:text-foreground hover:underline"
                                    data-test="usage-violations-more"
                                    >{{
                                        $t(
                                            'And :count more in the traffic report.',
                                            {
                                                count: String(
                                                    usageViolationCount -
                                                        usageViolations.length,
                                                ),
                                            },
                                        )
                                    }}</Link
                                >
                            </li>
                            <li class="text-xs text-muted-foreground">
                                {{
                                    $t(
                                        'What happens to them is set on Panel settings.',
                                    )
                                }}
                            </li>
                        </ul>
                    </li>
                </ul>
            </section>

            <section
                class="flex flex-col overflow-hidden rounded-xl border"
                data-test="inventory"
            >
                <header class="px-4 pt-4 pb-3">
                    <Heading variant="small" title="Infrastructure" />
                </header>
                <ul class="flex flex-col divide-y border-t">
                    <li v-for="row in inventory" :key="row.label">
                        <Link
                            :href="row.href"
                            class="flex items-baseline gap-3 px-4 py-3 text-sm transition-colors outline-none hover:bg-muted/40 focus-visible:ring-[3px] focus-visible:ring-ring/50 focus-visible:ring-inset"
                        >
                            <span class="flex-1">{{ $t(row.label) }}</span>
                            <span
                                v-if="row.detail"
                                class="text-xs text-muted-foreground"
                            >
                                {{
                                    $t(row.detail.key, {
                                        count: row.detail.count,
                                    })
                                }}
                            </span>
                            <span class="font-medium tabular-nums">
                                {{ row.value }}
                            </span>
                        </Link>
                    </li>
                </ul>
            </section>
        </div>
    </div>
</template>
