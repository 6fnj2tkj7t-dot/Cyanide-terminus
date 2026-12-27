#!/usr/bin/env python3
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
def p(*a): return os.path.join(ROOT, *a)

MODEL = "iPhone18,2"
BUILD = "24A437"
BASE_BUILD = "24A446"
SLIDE_CACHE = "40438000 39400"
BT_ID = "bt-1798391479-518807"

# 1) إنشاء بروفايل JSON من 24A446 + بيانات 24A437
src_profile = p("tools/terminus/device_profiles/iphone18,2-24a446.json")
dst_profile = p("tools/terminus/device_profiles/iphone18,2-24a437.json")

if not os.path.exists(src_profile):
    print("[!] لم أجد iphone18,2-24a446.json — تأكد أنك شغلت السكربت من جذر الريبو")
    sys.exit(1)

with open(src_profile, "r", encoding="utf-8") as f:
    prof = json.load(f)

prof["status"] = "candidate"
prof["model"] = MODEL
prof["build"] = BUILD
prof["ios_version"] = "27.0.0"
prof["slide_cache"] = {"bt_id": BT_ID, "base": "0x40438000", "size": "0x39400", "raw": SLIDE_CACHE}
prof["kernel_va_window"] = {"min": "0xfffffe0000000000", "max": "0xfffffe8000000000"}

prof.setdefault("evidence", {})
prof["evidence"].update({
    "slide_cache": "krw_slide_cache.txt from working lara-f2 on iPhone18,2 / 24A437: 40438000 39400",
    "remote_call_offsets": "Extracted from lara-f2 Offsets UI on iPhone18,2 / 24A437",
    "termius_ane_geometry": "Cloned from adjacent iPhone18,2 24A446 profile (same A19/ANE layout; lara-f2 verified working on 24A437)"
})
prof["remote_call_offsets"] = {
    "off_ipc_space_is_table": "0x48",
    "off_ipc_entry_ie_object": "0x0",
    "off_ipc_port_ip_kobject": "0x50",
    "off_arm_saved_state64_pc": "0x0",
    "off_arm_saved_state64_lr": "0x0",
    "off_arm_saved_state_uss_ss_64": "0x0",
    "off_arm_kernel_saved_state_sp": "0x60",
    "off_vm_map_hdr": "0x0",
    "off_vm_map_header_nentries": "0x28",
    "off_vm_map_header_links_next": "0x0",
    "off_vm_map_entry_links_next": "0x8",
    "off_vm_map_entry_vme_object_or_delta": "0x28",
    "off_vm_map_entry_vme_alias": "0x30",
    "off_vm_object_vo_un1_vou_size": "0x18",
    "off_vm_object_ref_count": "0x28",
    "off_vm_named_entry_backing_copy": "0x10",
    "off_vm_named_entry_size": "0x20",
    "off_proc_p_list_le_next": "0x0",
    "off_proc_p_list_le_prev": "0x8",
    "off_proc_p_proc_ro": "0x18",
    "off_proc_p_pid": "0x60",
    "off_proc_p_fd": "0xd0",
    "off_proc_p_flag": "0x454",
    "off_proc_p_textvp": "0x538",
    "off_thread_ast": "0x43c",
    "off_thread_task_threads_next": "0x410",
    "off_thread_t_tro": "0x420",
    "off_thread_ro_tro_proc": "0x18",
    "off_thread_ro_tro_task": "0x28",
    "off_thread_machine_upcb": "0x110",
    "off_thread_machine_contextdata": "0x108",
    "off_thread_ctid": "0x4f8",
    "off_thread_options": "0xc8",
    "off_thread_mutex_lck_mtx_data": "0x448",
    "off_thread_machine_kstackptr": "0x150",
    "off_thread_machine_jop_pid": "0x1d8",
    "off_thread_machine_rop_pid": "0x1d0",
    "off_thread_guard_exc_info_code": "0x3c8",
    "off_thread_mach_exc_info_code": "0x3c8",
    "off_thread_mach_exc_info_os_reason": "0x3c0",
    "off_thread_mach_exc_info_exception_code": "0x3c4",
    "off_vnode_v_usecount": "0x60",
    "off_vnode_v_iocount": "0x64",
    "off_vnode_v_writecount": "0xb0",
    "off_vnode_v_flag": "0x54",
    "off_vnode_v_mount": "0xd8",
    "off_vnode_v_ncchildren_tqh_first": "0x30",
    "off_vnode_v_nclinks_lh_first": "0x40",
    "off_vnode_v_parent": "0xc0",
    "off_vnode_v_data": "0xe0",
    "off_vnode_v_name": "0xb8",
    "off_mount_mnt_flag": "0x0",
    "off_namecache_nc_vp": "0x50",
    "off_namecache_nc_child_tqe_next": "0x10",
    "off_fileproc_fp_glob": "0x10",
    "off_fileglob_fg_data": "0x38",
    "off_fileglob_fg_flag": "0x10",
    "off_label_l_perpolicy_amfi": "0x8",
    "off_label_l_perpolicy_sandbox": "0x10",
    "sizeof_ipc_entry": "0x18",
    "smr_base": "0x2",
    "t1sz_boot": "0x16",
    "off_inpcb_inp_list_le_next": "0x0",
    "off_inpcb_inp_pcbinfo": "0x0",
    "off_inpcb_inp_socket": "0x0",
    "off_inpcbinfo_ipi_zone": "0x0",
    "off_inpcb_inp_depend6_inp6_icmp6filt": "0x0",
    "off_inpcb_inp_depend6_inp6_chksum": "0x0",
    "off_socket_so_usecount": "0x0",
    "off_socket_so_proto": "0x0",
    "off_socket_so_background_thread": "0x0",
    "off_kalloc_type_view_kt_zv_zv_name": "0x0"
}

with open(dst_profile, "w", encoding="utf-8") as f:
    json.dump(prof, f, indent=2)

# نسخة من ملف الكاش لو الكود يقرأه
with open(p("tools/terminus/device_profiles/krw_slide_cache.txt"), "w") as f:
    f.write(f"{BT_ID}|{BUILD}|{MODEL}\n{SLIDE_CACHE}\n")

# 2) allproc-anchors.json
anchors_path = p("tools/terminus/device_profiles/allproc-anchors.json")
if os.path.exists(anchors_path):
    with open(anchors_path, "r", encoding="utf-8") as f:
        anchors = json.load(f)
    if isinstance(anchors, dict):
        base_anchor = anchors.get(BASE_BUILD) or anchors.get("iphone18,2-24a446")
        anchors[BUILD] = base_anchor if base_anchor else {"model": MODEL, "build": BUILD, "source": "cloned 24A446 anchor (same A19 kernelbase)"}
    elif isinstance(anchors, list):
        anchors.append({"model": MODEL, "build": BUILD, "source": "cloned 24A446 anchor"})
    with open(anchors_path, "w", encoding="utf-8") as f:
        json.dump(anchors, f, indent=2)

# 3) تعديل offsets_24a94425.h
hdr_path = p("Cyanide/terminus/sources/krw/offsets_24a94425.h")
hdr = open(hdr_path, "r", encoding="utf-8").read()

# إضافة enum
if "iPhone18_2_24A437" not in hdr:
    hdr = re.sub(
        r"(typedef\s+enum\s*\{)",
        r"\1\n    KRWDuoRemoteCallTarget_iPhone18_2_24A437, // iPhone18,2 iOS 27.0.0",
        hdr, count=1
    )

block_code = """
// iPhone18,2 (iPhone 17 Pro Max) — iOS 27.0.0 (24A437)
static const KRWDuoRemoteCallOffsets kKRWDuoRemoteCallOffsets_iPhone18_2_24A437 = {
    .off_ipc_space_is_table = 0x48,
    .off_ipc_entry_ie_object = 0x0,
    .off_ipc_port_ip_kobject = 0x50,
    .off_arm_saved_state64_pc = 0x0,
    .off_arm_saved_state64_lr = 0x0,
    .off_arm_saved_state_uss_ss_64 = 0x0,
    .off_arm_kernel_saved_state_sp = 0x60,
    .off_vm_map_hdr = 0x0,
    .off_vm_map_header_nentries = 0x28,
    .off_vm_map_header_links_next = 0x0,
    .off_vm_map_entry_links_next = 0x8,
    .off_vm_map_entry_vme_object_or_delta = 0x28,
    .off_vm_map_entry_vme_alias = 0x30,
    .off_vm_object_vo_un1_vou_size = 0x18,
    .off_vm_object_ref_count = 0x28,
    .off_vm_named_entry_backing_copy = 0x10,
    .off_vm_named_entry_size = 0x20,
    .off_proc_p_list_le_next = 0x0,
    .off_proc_p_list_le_prev = 0x8,
    .off_proc_p_proc_ro = 0x18,
    .off_proc_p_pid = 0x60,
    .off_proc_p_fd = 0xD0,
    .off_proc_p_flag = 0x454,
    .off_proc_p_textvp = 0x538,
    .off_thread_ast = 0x43C,
    .off_thread_task_threads_next = 0x410,
    .off_thread_t_tro = 0x420,
    .off_thread_ro_tro_proc = 0x18,
    .off_thread_ro_tro_task = 0x28,
    .off_thread_machine_upcb = 0x110,
    .off_thread_machine_contextdata = 0x108,
    .off_thread_ctid = 0x4F8,
    .off_thread_options = 0xC8,
    .off_thread_mutex_lck_mtx_data = 0x448,
    .off_thread_machine_kstackptr = 0x150,
    .off_thread_machine_jop_pid = 0x1D8,
    .off_thread_machine_rop_pid = 0x1D0,
    .off_thread_guard_exc_info_code = 0x3C8,
    .off_thread_mach_exc_info_code = 0x3C8,
    .off_thread_mach_exc_info_os_reason = 0x3C0,
    .off_thread_mach_exc_info_exception_code = 0x3C4,
    .off_vnode_v_usecount = 0x60,
    .off_vnode_v_iocount = 0x64,
    .off_vnode_v_writecount = 0xB0,
    .off_vnode_v_flag = 0x54,
    .off_vnode_v_mount = 0xD8,
    .off_vnode_v_ncchildren_tqh_first = 0x30,
    .off_vnode_v_nclinks_lh_first = 0x40,
    .off_vnode_v_parent = 0xC0,
    .off_vnode_v_data = 0xE0,
    .off_vnode_v_name = 0xB8,
    .off_mount_mnt_flag = 0x0,
    .off_namecache_nc_vp = 0x50,
    .off_namecache_nc_child_tqe_next = 0x10,
    .off_fileproc_fp_glob = 0x10,
    .off_fileglob_fg_data = 0x38,
    .off_fileglob_fg_flag = 0x10,
    .off_label_l_perpolicy_amfi = 0x8,
    .off_label_l_perpolicy_sandbox = 0x10,
    .sizeof_ipc_entry = 0x18,
    .smr_base = 0x2,
    .t1sz_boot = 0x16,
    .off_inpcb_inp_list_le_next = 0x0,
    .off_inpcb_inp_pcbinfo = 0x0,
    .off_inpcb_inp_socket = 0x0,
    .off_inpcbinfo_ipi_zone = 0x0,
    .off_inpcb_inp_depend6_inp6_icmp6filt = 0x0,
    .off_inpcb_inp_depend6_inp6_chksum = 0x0,
    .off_socket_so_usecount = 0x0,
    .off_socket_so_proto = 0x0,
    .off_socket_so_background_thread = 0x0,
    .off_kalloc_type_view_kt_zv_zv_name = 0x0,
};
"""

if "kKRWDuoRemoteCallOffsets_iPhone18_2_24A437" not in hdr:
    # إدخال البلوك قبل نهاية الملف أو بعد بلوك 24A446
    m = re.search(r"kKRWDuoRemoteCallOffsets_[A-Za-z0-9_]*24A446[A-Za-z0-9_]*\s*=\s*\{.*?\};", hdr, re.S)
    if m:
        pos = m.end()
        hdr = hdr[:pos] + "\n" + block_code + "\n" + hdr[pos:]
    else:
        hdr = hdr + "\n" + block_code + "\n"

# إضافة case في KRWDuoRemoteCallCurrentTarget / switch
if '"24A437"' not in hdr:
    hdr = hdr.replace(
        '"24A446"',
        '"24A446" || strcmp(build, "24A437") == 0'
    )
    # fallback: إضافة return مباشر قبل return default / NULL
    hdr = hdr.replace(
        "return KRWDuoRemoteCallTarget_iPhone18_2_24A446;",
        'if (strcmp(build, "24A437") == 0) return KRWDuoRemoteCallTarget_iPhone18_2_24A437;\n        return KRWDuoRemoteCallTarget_iPhone18_2_24A446;'
    )

with open(hdr_path, "w", encoding="utf-8") as f:
    f.write(hdr)

# 4) target_profile.m
tp_path = p("Cyanide/terminus/sources/krw/target_profile.m")
if os.path.exists(tp_path):
    tp = open(tp_path, "r", encoding="utf-8").read()
    if "24A437" not in tp:
        # نسخ صف 24A446 وتعديله
        row = '\n    { .model = "iPhone18,2", .build = "24A437", .profile = "iphone18,2-24a437", .status = "candidate" },\n'
        tp = re.sub(r"(\};)", row + r"\1", tp, count=1)
        open(tp_path, "w", encoding="utf-8").write(tp)

# 5) terminus_backend.m
tb_path = p("Cyanide/kexploit/terminus_backend.m")
if os.path.exists(tb_path):
    tb = open(tb_path, "r", encoding="utf-8").read()
    if "24A437" not in tb:
        if "TerminusCyanideOffsetsSupported" in tb:
            tb = tb.replace(
                'return strcmp(build, "24A446") == 0;',
                'return strcmp(build, "24A446") == 0 || strcmp(build, "24A437") == 0;'
            )
            tb = tb.replace(
                '"24A446")',
                '"24A446") || strstr(build, "24A437")'
            )
        open(tb_path, "w", encoding="utf-8").write(tb)

print("[✓] تم إنشاء iphone18,2-24a437.json")
print("[✓] تم تحديث offsets_24a94425.h / target_profile.m / terminus_backend.m / allproc-anchors.json")
print("[✓] جاهز للبناء")