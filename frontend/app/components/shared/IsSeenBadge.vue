<script lang="ts" setup>
import { useI18n } from "vue-i18n";

interface Props {
    isSeen: boolean;
}

const props = defineProps<Props>();

const { t } = useI18n();

const isSeenMap = computed<
    Record<string, { label: string; colorClass: string }>
>(() => ({
    true: { label: t("Yes"), colorClass: "text-bg-info" },
    false: { label: t("No"), colorClass: "text-bg-gray" },
}));

const badgeData = computed(
    () => isSeenMap.value[props.isSeen.toString()] ?? null,
);
</script>

<template>
    <span
        v-if="badgeData"
        :class="`badge rounded-pill ${badgeData.colorClass}`"
    >
        {{ badgeData.label }}
    </span>
</template>
