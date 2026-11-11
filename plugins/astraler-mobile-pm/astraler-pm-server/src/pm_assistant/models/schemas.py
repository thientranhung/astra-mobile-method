"""Pydantic models for PM Assistant tool inputs and outputs."""

from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator


# === Sprint Planning ===

class BacklogItem(BaseModel):
    title: str = Field(description="Task title")
    story_points: int = Field(ge=0, description="Story points estimate")
    priority: str = Field(default="medium", description="Priority level: high, medium, or low")
    dependencies: list[str] = Field(default_factory=list, description="Titles of tasks this depends on")

    @field_validator("priority")
    @classmethod
    def validate_priority(cls, v: str) -> str:
        v = v.lower().strip()
        if v not in ("high", "medium", "low"):
            raise ValueError(f"Priority must be high, medium, or low — got '{v}'")
        return v


class SprintPlanInput(BaseModel):
    sprint_goal: str = Field(min_length=1, description="Sprint goal statement")
    backlog_items: list[BacklogItem] = Field(min_length=1, description="Backlog items to plan")
    team_capacity: int = Field(gt=0, description="Total story points the team can deliver")
    sprint_duration_weeks: int = Field(default=2, ge=1, le=4, description="Sprint duration in weeks")


# === App Review Analysis ===

class AppReviewInput(BaseModel):
    reviews: str = Field(min_length=1, description="Reviews text or CSV data from App Store / Play Console")
    app_name: str = Field(default="", description="App name")
    platform: str = Field(default="both", description="Platform: iOS, Android, or both")
    focus: str = Field(default="all", description="Analysis focus: all, bugs, feature_requests, ux, or sentiment")

    @field_validator("focus")
    @classmethod
    def validate_focus(cls, v: str) -> str:
        v = v.lower().strip()
        if v not in ("all", "bugs", "feature_requests", "ux", "sentiment"):
            raise ValueError(f"Focus must be all, bugs, feature_requests, ux, or sentiment — got '{v}'")
        return v


# === Release Notes Generator ===

class ChangeItem(BaseModel):
    type: str = Field(description="Change type: feature, fix, or improvement")
    title: str = Field(min_length=1, description="Change title")
    description: str = Field(default="", description="Detailed description")

    @field_validator("type")
    @classmethod
    def validate_type(cls, v: str) -> str:
        v = v.lower().strip()
        if v not in ("feature", "fix", "improvement"):
            raise ValueError(f"Type must be feature, fix, or improvement — got '{v}'")
        return v


class ReleaseNotesInput(BaseModel):
    version: str = Field(min_length=1, description="Version number (e.g., 2.5.0)")
    platform: str = Field(default="both", description="Platform: iOS, Android, or both")
    changes: list[ChangeItem] = Field(min_length=1, description="List of changes")
    audience: str = Field(default="app_store", description="Audience: app_store, internal, or public")

    @field_validator("audience")
    @classmethod
    def validate_audience(cls, v: str) -> str:
        v = v.lower().strip()
        if v not in ("app_store", "internal", "public"):
            raise ValueError(f"Audience must be app_store, internal, or public — got '{v}'")
        return v


# === ASO Keywords ===

class ASOInput(BaseModel):
    app_name: str = Field(min_length=1, description="App name")
    current_keywords: list[str] = Field(min_length=1, description="Current ASO keywords")
    competitor_keywords: list[str] = Field(default_factory=list, description="Competitor keywords to compare against")
    target_markets: list[str] = Field(default_factory=lambda: ["US"], description="Target markets")
    apptweak_data: str = Field(default="", description="JSON data exported from AppTweak (optional)")


# === Data Taxonomy Export ===
# NOTE: field order below must match header columns of
# amplitude_taxonomy_template.xlsx. Update both when the template changes.

_VALID_SCOPES = {"template", "app-specific"}
_VALID_EVENT_SOURCES = {"front end", "back end", "amplitude sdk", "amplitude"}
_VALID_USER_PROP_SOURCES = {"app", "backend", "amplitude"}
_VALID_DATA_TYPES = {"string", "boolean", "integer", "float", "long", "int"}

_SCOPE_CANON = {"template": "template", "app-specific": "app-specific"}
_EVENT_SOURCE_CANON = {
    "front end": "Front end",
    "back end": "Back end",
    "amplitude sdk": "Amplitude SDK",
    "amplitude": "Amplitude",
}
_USER_PROP_SOURCE_CANON = {"app": "App", "backend": "Backend", "amplitude": "Amplitude"}
_DATA_TYPE_CANON = {
    "string": "string",
    "boolean": "boolean",
    "integer": "integer",
    "int": "integer",
    "long": "long",
    "float": "float",
}


def _normalize_enum(value: str, allowed: set[str], canonical: dict[str, str], label: str) -> str:
    key = value.strip().lower()
    if key not in allowed:
        raise ValueError(f"{label} must be one of {sorted(allowed)} — got '{value}'")
    return canonical[key]


class TaxonomyEvent(BaseModel):
    # Must match the Category cell values in the Events & Properties Template, because
    # export_taxonomy_to_xlsx appends these rows beside the template's own. This field
    # said UPPER CASE and the template's cells are Title Case, so every export put two
    # spellings in one column. Verified against v3.0: Subscription, In-App, Auth,
    # Onboarding, Paywall, Amplitude Default, Notification, Experiment. The ALL-CAPS
    # strings in the template are section banner rows, not values.
    category: str = Field(description="Event category — Title Case, matching the template's Category cells. One of: 'Onboarding', 'Paywall', 'Subscription', 'In-App', 'Auth', 'Notification', 'Amplitude Default', 'Experiment'")
    event_name_display: str = Field(description="Display name — Title Case, Noun + Verb. Example: 'Paywall Viewed', 'Video Watched'")
    scope: str = Field(default="app-specific", description="'template' or 'app-specific'")
    ingested_name: str = Field(description="Technical name — snake_case. Example: 'paywall_viewed', 'video_watched'")
    source: str = Field(description="Where the event fires: 'Front end', 'Back end', 'Amplitude SDK', or 'Amplitude'")
    trigger_description: str = Field(description="When exactly the event fires. Example: 'Fired when user views a paywall screen'")
    event_properties: list[str] = Field(default_factory=list, description="Property display names. Example: ['paywall id', 'placement']")
    user_properties_to_set: list[str] = Field(default_factory=list, description="User property display names updated by event. Example: ['subscription status']")
    implementation_notes: str = Field(default="", description="Dev notes, edge cases. Example: 'Debounce 500ms to avoid duplicates'")

    @field_validator("scope")
    @classmethod
    def _scope(cls, v: str) -> str:
        return _normalize_enum(v, _VALID_SCOPES, _SCOPE_CANON, "scope")

    @field_validator("source")
    @classmethod
    def _source(cls, v: str) -> str:
        return _normalize_enum(v, _VALID_EVENT_SOURCES, _EVENT_SOURCE_CANON, "source")


class TaxonomyEventProperty(BaseModel):
    property_name: str = Field(description="Display name — lowercase, NO underscore. Example: 'paywall id', 'from background'")
    ingested_name: str = Field(description="Technical name — snake_case. Example: 'paywall_id', 'from_background'")
    scope: str = Field(default="app-specific", description="'template' or 'app-specific'")
    data_type: str = Field(description="'string', 'boolean', 'integer', or 'float'")
    description: str = Field(description="What it contains. Example: 'Unique id assigned to each paywall variant'")
    sample_values: list[str] = Field(default_factory=list, description="2-3 realistic examples. Example: ['myDMV_longpaywall', 'myDMV_togglepaywall']")
    used_by_events: list[str] = Field(default_factory=list, description="Events that send this property. Example: ['Paywall Viewed', 'Trial Started']")

    @field_validator("scope")
    @classmethod
    def _scope(cls, v: str) -> str:
        return _normalize_enum(v, _VALID_SCOPES, _SCOPE_CANON, "scope")

    @field_validator("data_type")
    @classmethod
    def _dtype(cls, v: str) -> str:
        return _normalize_enum(v, _VALID_DATA_TYPES, _DATA_TYPE_CANON, "data_type")


class TaxonomyUserProperty(BaseModel):
    property_name: str = Field(description="Display name — lowercase, NO underscore. Example: 'access level', 'subscription status'")
    ingested_name: str = Field(description="Technical name — snake_case. Example: 'access_level', 'subscription_status'")
    source: str = Field(default="App", description="Who sets it: 'App', 'Backend', or 'Amplitude'")
    scope: str = Field(default="app-specific", description="'template' or 'app-specific'")
    data_type: str = Field(description="'string', 'boolean', 'integer', or 'float'")
    description: str = Field(description="What it tracks about the user. Example: 'Current subscription state'")
    sample_values: list[str] = Field(default_factory=list, description="Examples. Example: ['active', 'cancelled', 'expired']")
    set_by_events: list[str] = Field(default_factory=list, description="Events that update this user property. Example: ['trial_started', 'subscription_renewed']")

    @field_validator("scope")
    @classmethod
    def _scope(cls, v: str) -> str:
        return _normalize_enum(v, _VALID_SCOPES, _SCOPE_CANON, "scope")

    @field_validator("source")
    @classmethod
    def _source(cls, v: str) -> str:
        return _normalize_enum(v, _VALID_USER_PROP_SOURCES, _USER_PROP_SOURCE_CANON, "source")

    @field_validator("data_type")
    @classmethod
    def _dtype(cls, v: str) -> str:
        return _normalize_enum(v, _VALID_DATA_TYPES, _DATA_TYPE_CANON, "data_type")


class TaxonomyExportInput(BaseModel):
    feature_name: str = Field(min_length=1, max_length=100, description="Feature name for output filename. Example: 'Video Player'")
    events: list[TaxonomyEvent] = Field(default_factory=list, max_length=500, description="Events to export (max 500)")
    event_properties: list[TaxonomyEventProperty] = Field(default_factory=list, max_length=500, description="Event properties to export (max 500)")
    user_properties: list[TaxonomyUserProperty] = Field(default_factory=list, max_length=500, description="User properties to export (max 500)")

    @field_validator("feature_name")
    @classmethod
    def _feature_name(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("feature_name must not be blank")
        return v


# === Project Context Manifest (schema_version: 1) ===
# Stored as markdown+YAML frontmatter at <repo>/project-context/<slug>.md
# Read via get_project_context MCP tool. Consumed by any skill that needs
# app-level context (Figma flows, analytics IDs, team info).
# When extending: bump PROJECT_CONTEXT_SCHEMA_VERSION and add migration in project_context.py.

PROJECT_CONTEXT_SCHEMA_VERSION = 6  # 6: stage + waiting_on (2026-11-11)

# Where the app is in its life. The first three follow the PM Workflow stages in
# setup/pm-assistant.md (1-2 discovery, 3-5 strategy, 6-7 definition); the rest come after the PRD.
# Unset means an app from before v6: treat it as `growth`, a live app.
PROJECT_STAGES = ("discovery", "strategy", "definition", "design", "build", "launch", "growth")
PRE_LAUNCH_STAGES = ("discovery", "strategy", "definition", "design", "build")
ProjectStage = Literal["discovery", "strategy", "definition", "design", "build", "launch", "growth"]


class ProjectAppInfo(BaseModel):
    slug: str = Field(description="Filename-safe app identifier. Example: 'tanning-app'")
    name: str = Field(description="Human-readable app name. Example: 'Tanning App'")
    bundle_id_ios: Optional[str] = Field(default=None, description="iOS bundle id. Example: 'com.example.tanning'")
    bundle_id_android: Optional[str] = Field(default=None, description="Android package name")
    platforms: list[str] = Field(default_factory=list, description="['iOS', 'Android']")
    category: Optional[str] = Field(default=None, description="Store category. Example: 'Health & Fitness'")
    target_markets: list[str] = Field(default_factory=list, description="['Vietnam', 'Southeast Asia', 'US']")
    app_store_url: Optional[str] = Field(default=None, description="iOS App Store URL")
    play_store_url: Optional[str] = Field(default=None, description="Google Play Store URL")


class ProjectFigmaFile(BaseModel):
    label: str = Field(description="Role tag written by /astra-mobile-project-init: 'all-in-one', 'onboarding', "
                                   "'paywall', 'feature', 'design-system', 'wireframes', or a PM-chosen "
                                   "custom tag. The first four are flow-bearing; downstream skills discover "
                                   "flows from those and skip the rest. There is no 'production' label.")
    file_url: str = Field(description="Full Figma URL as pasted by the PM")
    file_key: str = Field(description="Parsed fileKey (or branchKey if branch URL)")
    is_branch: bool = Field(default=False, description="True if URL is a Figma branch")
    branch_key: Optional[str] = Field(default=None, description="Branch key, if applicable")


class ProjectFigmaContext(BaseModel):
    files: list[ProjectFigmaFile] = Field(default_factory=list, description="One or more Figma files for this app")
    last_refreshed_at: Optional[str] = Field(default=None, description="ISO date (YYYY-MM-DD) of last get_metadata refresh")


class ProjectRevenueConfig(BaseModel):
    """How to MEASURE revenue in this project, not what the revenue was.

    ARPPU, churn and trial-to-paid move every month; storing the figure goes
    stale silently and no skill can tell. Storing the query does not. Skills
    compute the figures at read time from this config and fall back to the
    static numbers in `monetization` only when the app has no data yet.
    """

    events: list[str] = Field(default_factory=list, description="Events that carry recurring revenue, in the app's own naming. Example: ['Subscription Renewed', 'Trial Converted']. This list is a claim that the revenue picture is COMPLETE, and it is usually written by whoever found the positive events. Money also leaves: check get_events for refund, chargeback and revocation events and either include them (testing the sign first — a refund event may carry positive revenue that must be subtracted) or label every downstream figure 'gross of refunds'. A real project's six-event list omitted a live 'Refund Issued', and refunds were 4.5% of net revenue. See MEASURING-REVENUE.md Step 1.")
    revenue_property: Optional[str] = Field(default=None, description="Event property holding gross revenue. Example: '$revenue'")
    net_revenue_property: Optional[str] = Field(default=None, description="Event property holding revenue after STORE COMMISSION, if the pipe supplies one. Example: 'net revenue est'. 'Net' here means net of the store's cut and nothing else — it is not net of refunds, which are a separate event and are governed by `events` above. Conflating the two overstates revenue by whatever the refund rate is.")
    refund_events: list[str] = Field(default_factory=list, description="Events where money goes back OUT — refunds, chargebacks, revocations. Kept separate from `events` because the revenue property's sign differs between them and summing the two lists blindly is wrong in one direction or the other. Example: ['Refund Issued']. Empty means CHECKED AND NONE EXIST, not 'not looked at' — if you have not looked, look: a real project ran every revenue figure gross-of-refunds for months while a live 'Refund Issued' sat unconfigured, worth 4.5% of net revenue.")
    refund_sign: Optional[str] = Field(default=None, description="Whether the revenue property on `refund_events` is already negative ('negative' — sum it straight) or positive and must be subtracted ('positive'). Test it once with a single query and record the answer here rather than making every skill re-derive it. Example: 'positive'")
    currency_property: Optional[str] = Field(default=None, description="Event property holding the transaction currency. Example: 'currency'")
    currency_filter: Optional[str] = Field(default=None, description="Single currency to filter to when the project does NOT normalise currencies — summing raw amounts across currencies is meaningless. Leave unset once Amplitude's target currency is configured. Example: 'USD'")
    period_property: Optional[str] = Field(default=None, description="Event property holding the billing period, used to read the plan mix. Example: 'subscription period'")
    source: Optional[str] = Field(default=None, description="What pipes these events in, so a break is traceable. Example: 'AppsFlyer ROI360 -> Amplitude'")


class ProjectOutcome(BaseModel):
    """An event that records whether something the user attempted worked.

    Hardware-adjacent apps live and die on these: a printer that pairs, a car
    that connects, a drone that binds. The question is always the same shape —
    which make/model/type has the worst success rate — while only the names
    change between apps, so the query belongs in config and the skill stays one
    skill.

    Measured on one app the day this was added: overall setup success 19.1%,
    with two models at zero successful setups across 4,064 attempts. Neither
    number was visible anywhere until someone grouped the outcome event by its
    entity property, which is precisely what nothing was set up to do weekly.
    """

    name: str = Field(description="Human label for the report. Example: 'Printer setup'")
    event: str = Field(description="Event carrying the outcome. Example: 'Printer Setup Result'")
    status_property: str = Field(description="Property holding the result. Example: 'status'")
    success_values: list[str] = Field(default_factory=list, description="Values that count as success. Example: ['completed']")
    failure_values: list[str] = Field(default_factory=list, description="Values that count as failure. Kept separate from success rather than inferred, because a third state — cancelled, timed out, unknown — belongs in neither and silently distorts the rate if folded into one.")
    entity_dimensions: list[str] = Field(default_factory=list, description="Properties to break the rate down by, most specific first. Example: ['printer model', 'printer brand', 'printer type']")
    min_volume: Optional[int] = Field(default=None, description="Attempts below which an entity is excluded from ranking. Without a floor the worst-performers table fills with entities that had four attempts, and the team stops reading it. Example: 50")
    value_aliases: dict[str, str] = Field(default_factory=dict, description="Entity values VERIFIED to be the same thing under two labels, mapping variant to canonical. Example: {'DeskJet 2800 series': 'DeskJet 2800'}. Unmerged variants split one entity's volume across two rows and push each below the volume floor. But merging on resemblance alone is the opposite error: query each label's outcome rate before adding it here, because two labels can be two populations (different app version, SDK path or code branch writing the value) and merging then averages a total failure into an unremarkable row. Seen on a real app: one label had 836 attempts and zero successes, its lookalike 126 attempts at 34%; merged they read 4.47%. Only record a merge you checked.")
    notes: Optional[str] = Field(default=None, description="Anything a reader needs to interpret the rate — known-broken entities, a firmware cutoff, a region restriction.")
    known_entities: dict[str, str] = Field(default_factory=dict, description="Every entity value seen so far, mapped to the date it first appeared. /astra-mobile-outcome-breakdown needs it to tell a genuinely new entity from one that was always present and only now crossed the volume floor — identical in one week's table, opposite meanings. Example: {'DeskJet 4300': '2026-08-16'}")
    market_absent: list[str] = Field(default_factory=list, description="Entities known to exist in the market and verified absent from this app's demand. Only fill this from the earliest event that records the user's choice (a brand picker, a model selector) — never from the outcome event, which by construction carries only entities that reached the outcome. And only from a query filtered to that specific value: a grouped query caps at 12 values, so a missing row and a thirteenth-ranked row are indistinguishable. Record the window checked alongside each entry. Leave empty when there is no intent event to check; an empty list costs nothing, while a wrong absence claim is quoted as market context and reaches roadmap decisions unchallenged. See EVIDENCE.md, 'Absence from one event is not absence from the product'.")


class ProjectAmplitudeContext(BaseModel):
    project_id: Optional[str] = Field(default=None, description="Amplitude project numeric id")
    api_key: Optional[str] = Field(default=None, description="Amplitude org/api key label (not the secret)")
    org_slug: Optional[str] = Field(default=None, description="Org slug from the Amplitude project URL, used to build chart links so a reader can verify a reported number. Example: 'kainsuite' from app.amplitude.com/analytics/kainsuite/... See EVIDENCE.md.")
    revenue: Optional[ProjectRevenueConfig] = None
    outcomes: list[ProjectOutcome] = Field(default_factory=list, description="Success/failure events to break down by entity. See /astra-mobile-outcome-breakdown.")


class ProjectBigQueryContext(BaseModel):
    project: Optional[str] = Field(default=None, description="GCP project id")
    dataset: Optional[str] = Field(default=None, description="BigQuery dataset. Example: 'analytics_123456789'")
    events_table: Optional[str] = Field(default=None, description="Main events table pattern")


class ProjectGA4Context(BaseModel):
    property_id: Optional[str] = Field(default=None, description="GA4 property id")


class ProjectAnalyticsMigration(BaseModel):
    """A tracking migration in progress, and the dates that bound it.

    An app moving between analytics stacks produces step changes that look
    exactly like growth or breakage. Without these dates every skill
    rediscovers the boundary from the data, or worse, doesn't — one app's
    ARPPU came out 66% low because a calendar month straddled the cutover,
    and two taxonomy defects traced back to properties added mid-migration.

    Server-side and client-side sources complete at different times, which is
    why they are separate fields: store-notification events (subscriptions,
    billing) cover every user the moment the pipe is connected, while SDK
    events only cover users who have updated the app, so they ramp for weeks.
    A ratio mixing the two across the ramp is measuring adoption of the SDK,
    not behaviour.
    """

    from_stack: Optional[str] = Field(default=None, description="Stack being replaced. Example: 'Firebase / GA4'")
    to_stack: Optional[str] = Field(default=None, description="Stack being adopted. Example: 'Amplitude'")
    client_start: Optional[str] = Field(default=None, description="ISO date the client SDK first sent data. Nothing before this exists in the new stack.")
    client_plateau: Optional[str] = Field(default=None, description="ISO date client coverage stopped growing. THE SAFE BOUNDARY: do not compare across it, and read any step change before it as migration, not as a finding.")
    server_complete: Optional[str] = Field(default=None, description="ISO date server-side events (subscriptions, billing) became complete. Usually much earlier than client_plateau.")
    status: Optional[str] = Field(default=None, description="'in_progress' | 'complete' | 'not_started'")
    notes: Optional[str] = Field(default=None, description="Anything that shifted mid-migration — a renamed property, a value spelling that changed, a property added late.")


class ProjectAnalyticsContext(BaseModel):
    amplitude: Optional[ProjectAmplitudeContext] = None
    bigquery: Optional[ProjectBigQueryContext] = None
    ga4: Optional[ProjectGA4Context] = None
    migration: Optional[ProjectAnalyticsMigration] = None


class ProjectTeamContext(BaseModel):
    jira_project: Optional[str] = Field(default=None, description="Jira project key. Example: 'MOB'")
    jira_project_url: Optional[str] = Field(default=None, description="Full Jira project URL")
    confluence_space: Optional[str] = Field(default=None, description="Confluence space key/name")
    confluence_space_url: Optional[str] = Field(default=None, description="Full Confluence space URL")
    pm: Optional[str] = Field(default=None, description="PM name or handle")
    north_star: Optional[str] = Field(default=None, description="North star metric definition")
    size: Optional[int] = Field(default=None, description="Team size (headcount)")
    sprint_duration_weeks: Optional[int] = Field(default=None, description="Sprint length in weeks (1 or 2)")
    sprint_cadence: Optional[str] = Field(default=None, description="e.g., 'Monday to Friday'")
    velocity_points: Optional[int] = Field(default=None, description="Average story points per sprint")
    estimation_scale: Optional[str] = Field(default=None, description="'Fibonacci 1-13' | 'T-shirt' | 'hours'")


class ProjectOKR(BaseModel):
    objective: str = Field(description="Qualitative goal")
    key_results: list[str] = Field(default_factory=list, description="Measurable KRs")


class ProjectOKRContext(BaseModel):
    quarter: Optional[str] = Field(default=None, description="e.g., 'Q2 2026'")
    okrs: list[ProjectOKR] = Field(default_factory=list)


class ProjectMetricsTargets(BaseModel):
    d1_retention: Optional[str] = Field(default=None, description="e.g., '>40%'")
    d7_retention: Optional[str] = Field(default=None, description="e.g., '>20%'")
    d30_retention: Optional[str] = Field(default=None, description="e.g., '>10%'")
    crash_free_rate: Optional[str] = Field(default=None, description="e.g., '>99.5%'")
    app_store_rating: Optional[str] = Field(default=None, description="e.g., '>= 4.5'")
    activation_rate: Optional[str] = Field(default=None, description="e.g., '>60%'")


class ProjectCompetitor(BaseModel):
    name: str = Field(description="Competitor app/product name")
    differentiator: Optional[str] = Field(default=None, description="1-line differentiator vs our product")
    app_store_url: Optional[str] = Field(default=None, description="App Store listing, so a watch can read pricing, positioning and reviews without asking each month")
    play_store_url: Optional[str] = Field(default=None, description="Play Store listing")


class ProjectCompetitorContext(BaseModel):
    competitors: list[ProjectCompetitor] = Field(default_factory=list)
    main_differentiator: Optional[str] = Field(default=None, description="Our main differentiator vs all competitors")


class ProjectMonetization(BaseModel):
    primary_model: Optional[str] = Field(default=None, description="'Subscription' | 'IAP' | 'Ads' | 'Freemium'")
    price_points: list[str] = Field(default_factory=list, description="Live prices as sold. Example: ['$4.99/week', '$29.99/year']")
    currency: Optional[str] = Field(default=None, description="Reporting currency for the figures below. Example: 'USD'")
    # FALLBACK ONLY. These are static snapshots of numbers that move every month.
    # When `analytics.amplitude.revenue` is configured, skills measure ARPPU,
    # churn and trial-to-paid at read time and ignore these. They exist for apps
    # with no data yet (/astra-mobile-lean-business-case on a pre-launch idea) and for when a
    # query fails. Anything written here should carry the month it was measured.
    arppu_monthly: Optional[str] = Field(default=None, description="FALLBACK. Average revenue per PAYING user per month. Only used when revenue cannot be measured. Stamp the period. Example: '$19.81 (Jul 2026, gross)'")
    arpu_monthly: Optional[str] = Field(default=None, description="FALLBACK. Average revenue per user per month across all active users. Stamp the period. Example: '$0.41 (Jul 2026)'")
    subscriber_churn_monthly: Optional[str] = Field(default=None, description="FALLBACK. Monthly subscriber churn rate, the denominator of LTV. Stamp the period. Example: '7% (Jul 2026)'")
    trial_to_paid_rate: Optional[str] = Field(default=None, description="FALLBACK. Trial-to-paid conversion. Stamp the period. Example: '38% (Jul 2026)'")
    store_commission: Optional[str] = Field(default=None, description="Blended store take, used to turn gross revenue into net when the revenue pipe has no net property. Measure it, don't assume 30% — the small-business rate and annual-subscriber rate are 15%. Example: '26%'")


class ProjectTechStack(BaseModel):
    frontend: Optional[str] = Field(default=None, description="Flutter | React Native | Swift/Kotlin native")
    backend: Optional[str] = Field(default=None, description="Firebase | AWS | custom")
    analytics: Optional[str] = Field(default=None, description="Amplitude | Mixpanel | GA4 + BigQuery")
    crash_reporting: Optional[str] = Field(default=None, description="Crashlytics | Sentry")
    aso_tool: Optional[str] = Field(default=None, description="AppTweak | Sensor Tower | AppFollow")
    messaging_spec: Optional[str] = Field(default=None, description="Link to where campaigns are actually defined — a sheet, a Notion page, a ticket. This is the third source /astra-mobile-campaign-audit needs: the playbook says what should exist and analytics says what fired, but only the spec says what was configured. Without it the audit infers intent from campaign names, which is how a trial-end reminder got audited as a billing-recovery campaign.")
    messaging: Optional[str] = Field(default=None, description="Where lifecycle campaigns are actually built and sent — Braze | CleverTap | OneSignal | Iterable | Firebase Messaging | none. /astra-mobile-campaign-audit needs this to say where to verify a campaign it cannot see in analytics; without it the tool gets guessed, and a guessed vendor sends the PM to a product they may not own.")
    ci_cd: Optional[str] = Field(default=None, description="GitHub Actions | Bitrise | Fastlane")


class ProjectCommPreferences(BaseModel):
    primary_language: Optional[str] = Field(default=None, description="'Vietnamese' | 'English' | 'Both'")
    standup_format: Optional[str] = Field(default=None, description="Daily sync | Async Slack | Weekly")
    slack_channels: list[str] = Field(default_factory=list, description="['#product', '#sprint', '#alerts']")


class FlowScreen(BaseModel):
    """Compact summary of a single screen inside a flow — cached from Figma get_design_context.

    Stored in manifest so skills (data-taxonomy, user-persona, feature-health-check)
    read once and reuse across sessions without re-fetching Figma content.
    """
    name: str = Field(description="Screen display name. Example: 'Welcome'")
    node_id: str = Field(description="Figma nodeId. Example: '42:157'")
    summary: str = Field(default="", description="1-2 sentence what this screen does / shows")
    user_actions: list[str] = Field(default_factory=list, description="Tap/swipe/view actions on this screen. Used by /astra-mobile-data-taxonomy to derive events.")


class KeyEventPart(BaseModel):
    """One event that counts as the Key Event, optionally narrowed to its success case."""

    event: str = Field(description="Event name exactly as the project fires it. Example: 'Printer Setup Result'")
    filter: Optional[str] = Field(default=None, description="Condition narrowing it to success, where the event alone is not enough. An outcome event usually fires on failure too, so the unfiltered count treats failures as activations. Example: 'status = completed'")


class ProjectFlow(BaseModel):
    page: str = Field(description="Figma page/frame name. Example: 'Onboarding'")
    node_id: str = Field(description="Figma nodeId. Example: '42:156'")
    # Same vocabulary as TaxonomyEvent.category, because /astra-mobile-data-taxonomy Mode B reads
    # flows[] straight in as its checklist. Manifests written before 2026-08-27 hold
    # ALL-CAPS values; map them rather than rewriting, and note that MONETIZATION is
    # one-to-many — a paywall screen is 'Paywall', a manage-subscription screen is
    # 'Subscription', and only the flow's content decides which.
    category: str = Field(description="Taxonomy category — Title Case, matching the Events & Properties Template. One of: 'Onboarding', 'Paywall', 'Subscription', 'In-App', 'Auth', 'Notification', 'Experiment'")
    status: str = Field(default="fresh", description="'fresh' | 'stale' | 'missing' (set by refresh)")
    is_key_event: bool = Field(default=False, description="True if this flow contains the app's Key Event")
    key_event: list[KeyEventPart] = Field(default_factory=list, description="What to query for the Key Event, verified against get_events. A list because the behaviour is often reachable by more than one path: on one app a completed setup and an auto-discovered in-network connection are both 'connected a printer', and counting only the first undercounted it 4.4x. More than one entry means the union. Empty while the flag above is true means the Key Event is named but unqueryable — the render says so, loudly.")
    notes: str = Field(default="", description="Free-form notes from PM")
    screens: list[FlowScreen] = Field(default_factory=list, description="Cached screen summaries — populated by /astra-mobile-project-init to skip Figma fetches in downstream skills")
    screens_cached_at: Optional[str] = Field(default=None, description="ISO date of last get_design_context fetch for this flow")

    @field_validator("status")
    @classmethod
    def _status(cls, v: str) -> str:
        v = v.strip().lower()
        if v not in {"fresh", "stale", "missing"}:
            raise ValueError(f"status must be fresh|stale|missing — got '{v}'")
        return v


class ProjectBlockedAnalysis(BaseModel):
    """A question the data cannot currently answer, and what it would take.

    Skills discover these constantly and report them in prose, where they die
    with the report. The same missing event then blocks the next analysis, and
    the one after that, and nobody can say how much it is costing because the
    evidence was never in one place. Recording them here turns a recurring
    annoyance into a ranked backlog: `hit_count` is the priority, and it is a
    measured number rather than an opinion.
    """

    missing: str = Field(min_length=1, description="What does not exist, or exists but is unusable. Usually an event or property — 'an event recording that a print job succeeded; Print Started is intent-only' — but tracker hygiene counts too and recurs just as often: an unpopulated fixVersion makes release scope unqueryable, an empty story-point field makes velocity unmeasurable. Both blocked a skill on a real project, in consecutive runs. The test is not which system the gap is in; it is whether a question keeps going unanswered with nowhere to record that it did.")
    question: str = Field(default="", description="What cannot be answered without it. Example: 'whether print failures drive churn, and what share of print attempts work'")
    blocked_skills: list[str] = Field(default_factory=list, description="Skills that hit this gap, deduplicated. Example: ['retention-deep-dive', 'build-metric-tree', 'feature-health-check']")
    hit_count: int = Field(default=1, ge=1, description="How many times an analysis has been blocked by this. The ranking key — a gap that stops one report is a nuisance, one that stops six is a roadmap item.")
    first_seen: Optional[str] = Field(default=None, description="ISO date this gap was first recorded. Example: '2026-08-24'")
    last_seen: Optional[str] = Field(default=None, description="ISO date it most recently blocked something.")
    notes: Optional[str] = Field(default=None, description="What would fix it, or why it is harder than it looks.")


class ProjectWaitingOn(BaseModel):
    what: str = Field(min_length=1, description="What the project is waiting for. Example: 'Figma screens from the designer'")
    who: Optional[str] = Field(default=None, description="Who it is waiting on. Example: 'design team'")
    since: Optional[str] = Field(default=None, description="ISO date the wait started. Example: '2026-11-11'")
    expected: Optional[str] = Field(default=None, description="ISO date it is expected. Past this date the session hook flags it as overdue.")
    notes: Optional[str] = Field(default=None, description="Anything that changes what to do meanwhile.")


class ProjectContext(BaseModel):
    schema_version: int = Field(default=PROJECT_CONTEXT_SCHEMA_VERSION)
    app: ProjectAppInfo
    stage: Optional[ProjectStage] = Field(default=None, description="discovery | strategy | definition | design | build | launch | growth. Before `launch`, missing Figma, analytics or a tracker is expected, not a gap. Unset = a live app (growth). Suggested skills per stage: setup/stages.json.")
    waiting_on: list[ProjectWaitingOn] = Field(default_factory=list, max_length=30, description="External things the project is waiting for, e.g. Figma from the designer. Append with `waiting_on[+]`; remove an entry when it arrives.")
    figma: ProjectFigmaContext = Field(default_factory=ProjectFigmaContext)
    analytics: ProjectAnalyticsContext = Field(default_factory=ProjectAnalyticsContext)
    team: ProjectTeamContext = Field(default_factory=ProjectTeamContext)
    okrs: ProjectOKRContext = Field(default_factory=ProjectOKRContext)
    metrics_targets: ProjectMetricsTargets = Field(default_factory=ProjectMetricsTargets)
    competitors: ProjectCompetitorContext = Field(default_factory=ProjectCompetitorContext)
    monetization: ProjectMonetization = Field(default_factory=ProjectMonetization)
    tech_stack: ProjectTechStack = Field(default_factory=ProjectTechStack)
    comm_preferences: ProjectCommPreferences = Field(default_factory=ProjectCommPreferences)
    flows: list[ProjectFlow] = Field(default_factory=list, max_length=200)
    blocked_analyses: list[ProjectBlockedAnalysis] = Field(default_factory=list, max_length=100, description="Questions the current instrumentation cannot answer, accumulated across runs and ranked by hit_count. Read it, then write with update_project_context: `blocked_analyses[+]` to append a new gap, or `blocked_analyses[N].hit_count` to increment one already there. Never write the whole list — this is the field most likely to be added to by another run while you hold a copy, and a full-list write silently discards exactly the entries it exists to collect.")
    notes_markdown: str = Field(default="", description="Free-form PM notes (body section of the manifest)")


class GetProjectContextInput(BaseModel):
    slug: str = Field(min_length=1, description="App slug, e.g. 'tanning-app'")


class SaveProjectContextInput(BaseModel):
    context: ProjectContext
    overwrite: bool = Field(default=False, description="Allow overwriting an existing manifest")


# === A/B Test Analysis ===

class ABTestInput(BaseModel):
    test_name: str = Field(min_length=1, description="A/B test name")
    test_data: str = Field(min_length=1, description="JSON data from Firebase A/B Testing or similar tool")
    primary_metric: str = Field(min_length=1, description="Primary metric to evaluate")
    secondary_metrics: list[str] = Field(default_factory=list, description="Secondary metrics to monitor")
    confidence_threshold: float = Field(default=95.0, ge=80.0, le=99.9, description="Confidence threshold % for decision")
