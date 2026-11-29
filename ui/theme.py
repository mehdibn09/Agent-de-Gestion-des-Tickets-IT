"""Styles communs aux Ã©crans TicketAssist."""

STYLES = """
<style>
[data-testid="stHeader"] { background: transparent; }
[data-testid="stMainBlockContainer"] {
    max-width: 1420px;
    padding: 2.8rem clamp(1rem, 3.4vw, 3.5rem) 3rem;
}
[data-testid="stSidebar"] { border-right: 1px solid #dce5ee; }
[data-testid="stSidebar"] [data-testid="stSidebarContent"] { background: #f0f5fa; }

.ticket-hero {
    padding: clamp(1.45rem, 3vw, 2.65rem);
    color: #f8fafc;
    border-radius: 16px;
    background: radial-gradient(ellipse at 94% 8%, #245871 0%, transparent 55%),
                linear-gradient(115deg, #10263e 0%, #143951 100%);
}
.ticket-hero h1 {
    color: #fff;
    margin: 0 0 .45rem;
    padding: 0;
    font-size: clamp(1.8rem, 3.3vw, 2.85rem);
    line-height: 1.15;
    letter-spacing: -.035em;
}
.ticket-hero p { color: #d4e4ef; margin: 0; max-width: 42rem; line-height: 1.55; }

[data-testid="stTabs"] [role="tab"] {
    min-height: 2.8rem;
    padding-inline: .8rem;
    font-weight: 600;
}
[data-testid="stTabs"] [role="tablist"] { gap: .35rem; }
[data-testid="stTabs"] [role="tabpanel"] { padding-top: .5rem; }
[data-testid="stVerticalBlockBorderWrapper"] [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: transparent;
}
[data-testid="stMetric"] {
    padding: .65rem .78rem;
    background: #edf5f9;
    border: 1px solid #dce9f0;
    border-radius: 10px;
}
[data-testid="stMetricValue"] { font-size: 1.25rem; font-weight: 700; }
[data-testid="stMetricValue"] > div { white-space: normal; overflow-wrap: anywhere; }
.priorites {
    display: grid;
    grid-template-columns: auto 1fr;
    align-items: center;
    column-gap: .6rem;
    row-gap: .48rem;
    margin: .15rem 0 0;
    font-size: .9rem;
    color: #334b60;
}
.priorites dt {
    margin: 0;
    padding: .14rem .5rem;
    border-radius: 6px;
    font-weight: 700;
    text-align: center;
}
.priorites dd { margin: 0; }
.p1 { background: #fce7eb; color: #9c2142; }
.p2 { background: #ffefdb; color: #8a4716; }
.p3 { background: #e2effb; color: #1b5183; }
.p4 { background: #e1f3ed; color: #17614e; }

@media (max-width: 640px) {
    [data-testid="stMainBlockContainer"] { padding-top: 3.5rem; }
    [data-testid="stTabs"] [role="tab"] { padding-inline: .4rem; }
}
</style>
"""

