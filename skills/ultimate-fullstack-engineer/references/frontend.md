# UI/UX and Frontend Architecture

Observe existing brand, shared shell, role-specific information hierarchy, forms, states, RTL typography, navigation and viewport behavior before modifying pages. Create a reusable design system of typography, spacing, contrast tokens, focus states and navigation; preserve readable density rather than maximizing decoration.

For staff and admin workflows distinguish list/detail/create/edit/bulk action, permission boundaries, preview vs persisted effects, irreversible actions and confirmation. Support loading, errors, validation, empty results, filtering, pagination and accessible feedback. Show sensitive feature availability truthfully. Mobile-first responsive layouts must not break desktop work tables; use horizontal table scroll only with understandable labels and keyboard access. Avoid arbitrary CSS overrides that hide controls without eliminating inaccessible focus targets.

Review in a real browser when available. Compare header, sidebars, bottom navigation, active states and persisted values after reload/back/focus. Visual acceptance must coexist with real backend semantics; do not simulate a saved row as a live DB write.
