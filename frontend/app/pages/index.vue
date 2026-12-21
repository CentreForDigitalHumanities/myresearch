<script setup lang="ts">
import SeasonalCover from "~/components/frontpage/SeasonalCover.vue";
import RecentActivity from "~/components/frontpage/RecentActivity.vue";
definePageMeta({
    public: true,
});
</script>
<template>
    <div class="uu-content">
        <Title>{{ $t("MyResearch") }}</Title>
        <SeasonalCover />
        <div class="uu-hero">
            <h1>{{ $t("Home") }}</h1>
        </div>
        <div class="uu-sidebar-container uu-sidebar-right">
            <div class="uu-sidebar-content">
                <h2 class="uu-sidebar-header-linked">
                    {{ $t("What is MyResearch?") }}
                </h2>
                <div class="uu-container">
                    <p>
                        {{
                            $t(
                                'MyResearch is a portal that supports researchers in preparing their research (study).'
                            )
                        }}
                    </p>
                    <ul>
                        <li class="mb-2"><strong>{{ $t("For whom?") }}</strong>
                        {{
                            $t(
                                "Researchers from the Faculty of Humanities and the Faculty of Law, Economics and Governance at Utrecht University."
                            )
                        }}
                        </li>
                        <li class="mb-2"><strong>{{ $t("Why?") }}</strong>
                            {{
                                $t(
                                    "Some preparatory activities, such as completing the processing register and drawing up other GDPR documentation, are required by law. Others, such as drawing up a data management plan and applying for ethical assessment, stem from university or faculty policy."
                                )
                            }}
                        </li>
                        <li class="mb-2"><strong>{{ $t("What?") }}</strong>
                            <i18n-t 
                                keypath=" Currently, MyResearch consists of a {processingRegister} for personal data. In the future, you will also be able to generate data management plans and request ethical assessment here. The processing register is a requirement under the GDPR (General Data Protection Regulation)."
                            >
                                <template #processingRegister>
                                    <em>{{ $t( "processing register" ) }}</em>
                                </template>
                            </i18n-t>
                        </li>
                    </ul>
                </div>
            </div>
            <aside class="uu-sidebar pe-3">
                <RecentActivity />
            </aside>
        </div>
        <div class="uu-sidebar-container uu-sidebar-right uu-sidebar-sticky">
            <div class="uu-sidebar-content">
                <h2 class="uu-sidebar-header-linked">
                    {{ $t("Processing Register") }}
                </h2>
                <i18n-t
                    keypath="If you process {personalData} relating to one or more identifiable persons (usually participants) in your research, you are obliged to complete the processing register."
                    tag="p"
                >
                    <template #personalData>
                        <a href="https://utrechtuniversity.github.io/dataprivacyhandbook/personal-data.html" target="_blank">{{
                            $t( "personal data" )
                        }}
                        </a>
                    </template>
                </i18n-t>
                <p>
                    {{
                        $t(
                            "You do not need to have any knowledge of the GDPR: your registration is completed with the help of a practical questionnaire.",
                        )
                    }}
                </p>
            </div>
            <aside class="uu-sidebar pe-3"></aside>
        </div>
        <div class="uu-sidebar-container uu-sidebar-right uu-sidebar-sticky">
            <div class="uu-sidebar-content">
                <h2 class="uu-sidebar-header-linked">
                    {{ $t("Where can I start?") }}
                </h2>
                <p>
                    {{
                        $t(
                            "The conducting researcher registers the research activities per study. The definition of a “study” may differ per research project. If in doubt, we advise you to take this definition narrowly. That is, the activities required to answer one research question. You can always make additional registrations.",
                        )
                    }}
                </p>
                <p>
                    {{
                        $t(
                            'After logging in with your Solis ID, you can start right away by navigating to "New study".',
                        )
                    }}
                </p>
            </div>
            <aside class="uu-sidebar">
                <h2 class="uu-sidebar-header-linked">Contact</h2>
                <p>
                    {{
                        $t(
                            "For questions about the processing register contact the privacy officer:",
                        ) + " "
                    }}<a href="mailto:privacy.gw@uu.nl">privacy.gw@uu.nl</a> / <a href="mailto:privacy.rebo@uu.nl">privacy.rebo@uu.nl</a>
                </p>
                <p>
                    {{ $t("For technical issues relating to MyResearch:") + " "
                    }}<a href="mailto:portalsupport.gw@uu.nl"
                        >portalsupport.gw@uu.nl</a
                    >
                </p>
            </aside>
        </div>
        <div class="uu-sidebar-container uu-sidebar-right uu-sidebar-sticky">
            <div class="uu-sidebar-content"></div>
        </div>
    </div>
</template>

<style lang="scss" scoped>
.card {
    width: 60%;
}

.card-image-left {
    display: flex;

    & img {
        width: 30%;
    }
}
</style>
