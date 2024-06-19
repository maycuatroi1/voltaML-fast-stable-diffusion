from enum import Enum


class Samplers(Enum):
    EULER_A = "euler_a"
    EULER = "euler"
    LMS = "lms"
    HEUN = "heun"
    HEUNPP = "heunpp"
    DPM_FAST = "dpm_fast"
    DPM_ADAPTIVE = "dpm_adaptive"
    DPM2 = "dpm2"
    DPM2_A = "dpm2_a"
    DPMPP_2S_A = "dpmpp_2s_a"
    DPMPP_2M = "dpmpp_2m"
    DPMPP_2M_SHARP = "dpmpp_2m_sharp"
    DPMPP_SDE = "dpmpp_sde"
    DPMPP_2M_SDE = "dpmpp_2m_sde"
    DPMPP_3M_SDE = "dpmpp_3m_sde"
    UNIPC_MULTISTEP = "unipc_multistep"
    RESTART = "restart"
