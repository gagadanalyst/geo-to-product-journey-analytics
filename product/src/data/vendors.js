import posthog from "../../../docs/research/assessments/posthog.json";
import amplitude from "../../../docs/research/assessments/amplitude.json";
import mixpanel from "../../../docs/research/assessments/mixpanel.json";
import pendo from "../../../docs/research/assessments/pendo.json";

export const vendors = [posthog, amplitude, mixpanel, pendo];

export const vendorMeta = {
  posthog: { name: "PostHog", url: "https://posthog.com" },
  amplitude: { name: "Amplitude", url: "https://amplitude.com" },
  mixpanel: { name: "Mixpanel", url: "https://mixpanel.com" },
  pendo: { name: "Pendo", url: "https://www.pendo.io" }
};

export const categories = [
  { id: "core_analytics", name: "Core analytics", level: "Core", description: "Measure product usage and understand what users do.", capabilities: [
    ["event_analytics", "Event analytics", "Track actions people take in a product.", "Understand feature adoption and user behaviour."],
    ["funnels", "Funnels", "Follow users through a sequence of steps.", "Find where users abandon an important journey."],
    ["retention_analysis", "Retention analysis", "Measure whether users return over time.", "See whether a product keeps delivering value."],
    ["user_segmentation", "User segmentation", "Group users by shared traits or behaviour.", "Compare adoption across meaningful user groups."]
  ]},
  { id: "user_behaviour", name: "User behaviour", level: "Advanced", description: "Explore journeys and observe how people use interfaces.", capabilities: [
    ["user_journeys", "User journeys", "Explore the paths users take through a product.", "Understand common routes and unexpected journeys."],
    ["session_replay", "Session replay", "Review recordings of individual product sessions.", "See interaction context behind quantitative patterns."],
    ["heatmaps", "Heatmaps", "Visualise clicks, movement or scrolling on a page.", "Spot which interface areas attract attention."]
  ]},
  { id: "experimentation", name: "Experimentation", level: "Advanced", description: "Test changes and manage controlled feature releases.", capabilities: [
    ["ab_testing", "A/B testing", "Compare variants against a defined outcome.", "Evaluate whether a product change improves results."],
    ["feature_flags", "Feature flags", "Control feature availability for selected users.", "Release changes gradually and manage exposure."]
  ]},
  { id: "engagement", name: "Engagement", level: "Advanced", description: "Guide users and collect feedback inside the product.", capabilities: [
    ["in_app_guidance_onboarding", "In-app guidance and onboarding", "Use tours, walkthroughs or contextual help to guide users.", "Help people learn a product and complete key tasks."],
    ["surveys_feedback", "Surveys and feedback", "Collect structured feedback from users.", "Understand satisfaction, needs and friction."]
  ]},
  { id: "data_and_integration", name: "Data and integration", level: "Advanced · Optional", description: "Connect analytics with APIs, warehouses and other tools.", capabilities: [
    ["apis", "APIs", "Access or send product data through programmatic interfaces.", "Integrate analytics into internal tools and workflows."],
    ["data_export", "Data export", "Send or download product data for use elsewhere.", "Retain, analyse or activate data outside the platform."],
    ["data_warehouse_integration", "Data warehouse integration", "Connect product analytics with an external data warehouse.", "Combine product behaviour with broader business data."],
    ["third_party_data_integration", "Third-party data integration", "Exchange data with other applications and services.", "Connect product analytics to the wider data ecosystem."]
  ]}
];

export function getAssessment(vendorId, capabilityId) {
  return vendors.find((vendor) => vendor.vendor_id === vendorId)?.capabilities.find((item) => item.capability_id === capabilityId);
}

export function getVendorCounts(vendor) {
  return vendor.capabilities.reduce((counts, item) => {
    counts[item.status] = (counts[item.status] || 0) + 1;
    return counts;
  }, {});
}
