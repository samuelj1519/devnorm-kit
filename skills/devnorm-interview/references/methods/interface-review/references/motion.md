# Interface motion and states

Use only when this concern applies to the UI task. Use motion to explain feedback, relationships, and state changes. Cover normal, hover, focus, disabled, loading, error, and success. Respect reduced-motion preferences. Transitions must not block input, obscure errors, or provide the only state signal. Avoid unrelated decorative animation.

Verify actual visibility and interaction states in the target host. Static styles or DOM presence do not establish visibility. Keep the existing UI acceptance requirements and task scope.

For hover movement, keep the control's pointer hit area fixed and animate an inner element. Move the pointer over the edge, hold it there, and then move away. Confirm that the control responds steadily and remains usable.

When a transition conveys action feedback or a state change, replay the same interaction on the same target host, page, and viewport with reduced motion both on and off. Check that focus remains reachable, the action completes, and both settings lead to the same final state. If the host or setting is unavailable, record the unverified checks and the reason.

Source: adapted from pinned Impeccable animate.md. Retains Apache-2.0, NOTICE, and file-level adaptation provenance.
