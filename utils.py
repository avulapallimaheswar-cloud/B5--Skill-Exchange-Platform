"""Shared helpers: CSV I/O and a reusable CRUD page (search/filter, add, update, delete, analysis)."""
import os
from datetime import date
import pandas as pd
import streamlit as st

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
CATEGORIES = ["Technology", "Music", "Language", "Arts", "Fitness", "Cooking", "Business"]


def load(name):
    return pd.read_csv(os.path.join(DATA_DIR, name))


def save(df, name):
    df.to_csv(os.path.join(DATA_DIR, name), index=False)


def next_id(df, col, prefix):
    nums = pd.to_numeric(df[col].astype(str).str[len(prefix):], errors="coerce").dropna()
    return f"{prefix}{int(nums.max()) + 1 if len(nums) else 1:03d}"


def counts(series, name):
    c = series.value_counts().reset_index()
    c.columns = [name, "Count"]
    return c


def show(fig):
    try:
        st.plotly_chart(fig, width="stretch")
    except TypeError:  # older Streamlit
        st.plotly_chart(fig, use_container_width=True)


def field_input(col, spec, default=None, key=""):
    kind = spec[0]
    has = default is not None and not pd.isna(default)
    if kind == "select":
        opts = list(spec[1])
        return st.selectbox(col, opts, index=opts.index(default) if has and default in opts else 0, key=key)
    if kind == "int":
        return int(st.number_input(col, spec[1], spec[2], int(default) if has else spec[1], step=1, key=key))
    if kind == "float":
        return round(float(st.number_input(col, spec[1], spec[2], float(default) if has else spec[2], step=0.1, key=key)), 1)
    if kind == "date":
        return str(st.date_input(col, pd.to_datetime(default).date() if has else date.today(), key=key))
    if kind == "area":
        return st.text_area(col, str(default) if has else "", key=key)
    return st.text_input(col, str(default) if has else "", key=key)


def _flash(msg):
    st.session_state["_flash"] = msg
    st.rerun()


def crud_page(title, icon, file, id_col, prefix, fields, analysis, validate=None, can_delete=None):
    """validate(record)->error|None runs on add/update; can_delete(id)->error|None runs before delete."""
    st.set_page_config(page_title=f"SkillBridge – {title}", page_icon=icon, layout="wide")
    st.title(f"{icon} {title}")
    if "_flash" in st.session_state:
        st.success(st.session_state.pop("_flash"))

    df = load(file)
    label = list(fields)[0]
    t_view, t_add, t_upd, t_del, t_an = st.tabs(
        ["📋 View / Search / Filter", "➕ Add", "✏️ Update", "🗑️ Delete", "📊 Analysis & Charts"])

    with t_view:
        c1, c2, c3 = st.columns([3, 2, 1])
        q = c1.text_input("Search (any column)", key="search")
        sort_by = c2.selectbox("Sort by", list(df.columns), key="sort")
        asc = c3.checkbox("Ascending", True, key="asc")
        view = df
        if q:
            mask = view.astype(str).apply(lambda s: s.str.contains(q, case=False, regex=False)).any(axis=1)
            view = view[mask]
        sel_cols = [c for c, s in fields.items() if s[0] == "select"]
        if sel_cols:
            for ui, c in zip(st.columns(len(sel_cols)), sel_cols):
                pick = ui.multiselect(f"Filter: {c}", sorted(df[c].dropna().unique()), key=f"f_{c}")
                if pick:
                    view = view[view[c].isin(pick)]
        view = view.sort_values(sort_by, ascending=asc)
        st.caption(f"Showing {len(view)} of {len(df)} records")
        st.dataframe(view, hide_index=True, width="stretch")
        st.download_button("⬇️ Download CSV", view.to_csv(index=False), file_name=file, mime="text/csv")

    with t_add:
        new_id = next_id(df, id_col, prefix)
        with st.form("add_form", clear_on_submit=True):
            st.caption(f"New {id_col}: **{new_id}**")
            new = {id_col: new_id}
            for c, s in fields.items():
                new[c] = field_input(c, s, key=f"a_{c}")
            ok = st.form_submit_button("Add record")
        if ok:
            missing = [c for c, s in fields.items() if s[0] == "text" and not str(new[c]).strip()]
            err = validate(new) if validate and not missing else None
            if missing:
                st.error(f"Please fill in: {', '.join(missing)}")
            elif err:
                st.error(err)
            else:
                save(pd.concat([df, pd.DataFrame([new])], ignore_index=True), file)
                _flash(f"Added {new_id}.")

    with t_upd:
        if df.empty:
            st.info("No records to update.")
        else:
            rid = st.selectbox("Select record", df[id_col], key="u_sel",
                               format_func=lambda i: f"{i} – {df.loc[df[id_col] == i, label].iloc[0]}")
            row = df[df[id_col] == rid].iloc[0]
            with st.form("upd_form"):
                vals = {c: field_input(c, s, row[c], key=f"u_{rid}_{c}") for c, s in fields.items()}
                ok = st.form_submit_button("Save changes")
            if ok:
                missing = [c for c, s in fields.items() if s[0] == "text" and not str(vals[c]).strip()]
                err = validate(vals) if validate and not missing else None
                if missing:
                    st.error(f"Please fill in: {', '.join(missing)}")
                elif err:
                    st.error(err)
                else:
                    for c, v in vals.items():
                        df.loc[df[id_col] == rid, c] = v
                    save(df, file)
                    _flash(f"Updated {rid}.")

    with t_del:
        if df.empty:
            st.info("No records to delete.")
        else:
            rid = st.selectbox("Select record to delete", df[id_col], key="d_sel",
                               format_func=lambda i: f"{i} – {df.loc[df[id_col] == i, label].iloc[0]}")
            st.dataframe(df[df[id_col] == rid], hide_index=True, width="stretch")
            sure = st.checkbox("I confirm I want to delete this record", key="d_ok")
            if st.button("Delete record", type="primary", disabled=not sure):
                err = can_delete(rid) if can_delete else None
                if err:
                    st.error(err)
                    st.stop()
                save(df[df[id_col] != rid], file)
                _flash(f"Deleted {rid}.")

    with t_an:
        if df.empty:
            st.info("No data to analyse.")
        else:
            analysis(df)
