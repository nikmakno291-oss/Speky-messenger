slint::include_modules!();

use std::cell::Cell;
use std::rc::Rc;

struct Translation {
    language_name: &'static str,
    chats: &'static str,
    contacts: &'static str,
    calls: &'static str,
    settings: &'static str,
    page_titles: [&'static str; 4],
    page_descriptions: [&'static str; 4],
    server_status: &'static str,
    lightweight: &'static str,
    enabled: &'static str,
    disabled: &'static str,
    footer: &'static str,
}

const TRANSLATIONS: [Translation; 12] = [
    Translation {
        language_name: "Русский",
        chats: "Чаты",
        contacts: "Контакты",
        calls: "Звонки",
        settings: "Настройки",
        page_titles: ["Чаты", "Контакты", "Звонки", "Настройки"],
        page_descriptions: [
            "Ваши личные и групповые переписки появятся здесь после подключения сервера.",
            "Здесь будут ваши контакты SPEKY.",
            "История и функции звонков появятся после подключения серверной части.",
            "Настройте язык и производительность приложения.",
        ],
        server_status: "Сервер не подключён",
        lightweight: "Облегчённый режим",
        enabled: "Включён",
        disabled: "Выключен",
        footer: "SPEKY · Нативный клиент",
    },
    Translation {
        language_name: "English",
        chats: "Chats",
        contacts: "Contacts",
        calls: "Calls",
        settings: "Settings",
        page_titles: ["Chats", "Contacts", "Calls", "Settings"],
        page_descriptions: [
            "Your private and group conversations will appear here after the server is connected.",
            "Your SPEKY contacts will appear here.",
            "Call history and calling features will be available after the backend is connected.",
            "Configure the language and application performance.",
        ],
        server_status: "Server not connected",
        lightweight: "Lightweight mode",
        enabled: "On",
        disabled: "Off",
        footer: "SPEKY · Native client",
    },
    Translation {
        language_name: "Deutsch",
        chats: "Chats",
        contacts: "Kontakte",
        calls: "Anrufe",
        settings: "Einstellungen",
        page_titles: ["Chats", "Kontakte", "Anrufe", "Einstellungen"],
        page_descriptions: [
            "Deine privaten und Gruppen-Chats erscheinen nach der Serververbindung hier.",
            "Deine SPEKY-Kontakte erscheinen hier.",
            "Anrufverlauf und Anruffunktionen sind nach der Backend-Verbindung verfügbar.",
            "Sprache und Anwendungsleistung einstellen.",
        ],
        server_status: "Server nicht verbunden",
        lightweight: "Leichtmodus",
        enabled: "Ein",
        disabled: "Aus",
        footer: "SPEKY · Nativer Client",
    },
    Translation {
        language_name: "Français",
        chats: "Discussions",
        contacts: "Contacts",
        calls: "Appels",
        settings: "Paramètres",
        page_titles: ["Discussions", "Contacts", "Appels", "Paramètres"],
        page_descriptions: [
            "Vos conversations privées et de groupe apparaîtront ici après la connexion au serveur.",
            "Vos contacts SPEKY apparaîtront ici.",
            "L’historique et les fonctions d’appel seront disponibles après la connexion du serveur.",
            "Configurez la langue et les performances de l’application.",
        ],
        server_status: "Serveur non connecté",
        lightweight: "Mode léger",
        enabled: "Activé",
        disabled: "Désactivé",
        footer: "SPEKY · Client natif",
    },
    Translation {
        language_name: "Español",
        chats: "Chats",
        contacts: "Contactos",
        calls: "Llamadas",
        settings: "Ajustes",
        page_titles: ["Chats", "Contactos", "Llamadas", "Ajustes"],
        page_descriptions: [
            "Tus conversaciones privadas y grupales aparecerán aquí cuando se conecte el servidor.",
            "Aquí aparecerán tus contactos de SPEKY.",
            "El historial y las llamadas estarán disponibles al conectar el servidor.",
            "Configura el idioma y el rendimiento de la aplicación.",
        ],
        server_status: "Servidor sin conexión",
        lightweight: "Modo ligero",
        enabled: "Activado",
        disabled: "Desactivado",
        footer: "SPEKY · Cliente nativo",
    },
    Translation {
        language_name: "Português",
        chats: "Conversas",
        contacts: "Contatos",
        calls: "Chamadas",
        settings: "Configurações",
        page_titles: ["Conversas", "Contatos", "Chamadas", "Configurações"],
        page_descriptions: [
            "As suas conversas privadas e em grupo aparecerão aqui após a ligação ao servidor.",
            "Os seus contatos SPEKY aparecerão aqui.",
            "O histórico e os recursos de chamadas estarão disponíveis após a ligação ao servidor.",
            "Configure o idioma e o desempenho do aplicativo.",
        ],
        server_status: "Servidor desconectado",
        lightweight: "Modo leve",
        enabled: "Ativado",
        disabled: "Desativado",
        footer: "SPEKY · Cliente nativo",
    },
    Translation {
        language_name: "Türkçe",
        chats: "Sohbetler",
        contacts: "Kişiler",
        calls: "Aramalar",
        settings: "Ayarlar",
        page_titles: ["Sohbetler", "Kişiler", "Aramalar", "Ayarlar"],
        page_descriptions: [
            "Özel ve grup sohbetleriniz sunucu bağlandıktan sonra burada görünecek.",
            "SPEKY kişileriniz burada görünecek.",
            "Arama geçmişi ve arama özellikleri sunucu bağlandıktan sonra kullanılabilir.",
            "Dil ve uygulama performansını ayarlayın.",
        ],
        server_status: "Sunucu bağlı değil",
        lightweight: "Hafif mod",
        enabled: "Açık",
        disabled: "Kapalı",
        footer: "SPEKY · Yerel istemci",
    },
    Translation {
        language_name: "中文",
        chats: "聊天",
        contacts: "联系人",
        calls: "通话",
        settings: "设置",
        page_titles: ["聊天", "联系人", "通话", "设置"],
        page_descriptions: [
            "连接服务器后，你的私人聊天和群聊将显示在这里。",
            "你的 SPEKY 联系人将显示在这里。",
            "连接服务器后即可使用通话记录和通话功能。",
            "设置应用语言和性能。",
        ],
        server_status: "服务器未连接",
        lightweight: "轻量模式",
        enabled: "开启",
        disabled: "关闭",
        footer: "SPEKY · 原生客户端",
    },
    Translation {
        language_name: "日本語",
        chats: "チャット",
        contacts: "連絡先",
        calls: "通話",
        settings: "設定",
        page_titles: ["チャット", "連絡先", "通話", "設定"],
        page_descriptions: [
            "サーバー接続後、個人チャットとグループチャットがここに表示されます。",
            "SPEKY の連絡先がここに表示されます。",
            "サーバー接続後に通話履歴と通話機能を利用できます。",
            "言語とアプリのパフォーマンスを設定します。",
        ],
        server_status: "サーバー未接続",
        lightweight: "軽量モード",
        enabled: "オン",
        disabled: "オフ",
        footer: "SPEKY · ネイティブクライアント",
    },
    Translation {
        language_name: "한국어",
        chats: "채팅",
        contacts: "연락처",
        calls: "통화",
        settings: "설정",
        page_titles: ["채팅", "연락처", "통화", "설정"],
        page_descriptions: [
            "서버에 연결하면 개인 및 그룹 대화가 여기에 표시됩니다.",
            "SPEKY 연락처가 여기에 표시됩니다.",
            "서버 연결 후 통화 기록과 통화 기능을 사용할 수 있습니다.",
            "언어와 앱 성능을 설정합니다.",
        ],
        server_status: "서버 연결 안 됨",
        lightweight: "라이트 모드",
        enabled: "켜짐",
        disabled: "꺼짐",
        footer: "SPEKY · 네이티브 클라이언트",
    },
    Translation {
        language_name: "العربية",
        chats: "المحادثات",
        contacts: "جهات الاتصال",
        calls: "المكالمات",
        settings: "الإعدادات",
        page_titles: ["المحادثات", "جهات الاتصال", "المكالمات", "الإعدادات"],
        page_descriptions: [
            "ستظهر محادثاتك الخاصة والجماعية هنا بعد الاتصال بالخادم.",
            "ستظهر جهات اتصال SPEKY هنا.",
            "سيصبح سجل المكالمات وميزات الاتصال متاحًا بعد ربط الخادم.",
            "اضبط اللغة وأداء التطبيق.",
        ],
        server_status: "الخادم غير متصل",
        lightweight: "الوضع الخفيف",
        enabled: "مفعّل",
        disabled: "معطّل",
        footer: "SPEKY · تطبيق أصلي",
    },
    Translation {
        language_name: "Italiano",
        chats: "Chat",
        contacts: "Contatti",
        calls: "Chiamate",
        settings: "Impostazioni",
        page_titles: ["Chat", "Contatti", "Chiamate", "Impostazioni"],
        page_descriptions: [
            "Le conversazioni private e di gruppo appariranno qui dopo la connessione al server.",
            "I tuoi contatti SPEKY appariranno qui.",
            "Cronologia e funzioni di chiamata saranno disponibili dopo la connessione al server.",
            "Configura la lingua e le prestazioni dell'applicazione.",
        ],
        server_status: "Server non connesso",
        lightweight: "Modalità leggera",
        enabled: "Attiva",
        disabled: "Disattivata",
        footer: "SPEKY · Client nativo",
    },
];

fn apply_language(
    ui: &MainWindow,
    language_index: usize,
    active_page: i32,
    lightweight_enabled: bool,
) {
    let t = &TRANSLATIONS[language_index % TRANSLATIONS.len()];
    let page = active_page.clamp(0, 3) as usize;

    ui.set_app_name("SPEKY".into());
    ui.set_tagline("Private messaging".into());
    ui.set_chats_label(t.chats.into());
    ui.set_contacts_label(t.contacts.into());
    ui.set_calls_label(t.calls.into());
    ui.set_settings_label(t.settings.into());
    ui.set_page_title(t.page_titles[page].into());
    ui.set_page_description(t.page_descriptions[page].into());
    ui.set_server_status(t.server_status.into());
    ui.set_language_name(t.language_name.into());
    ui.set_lightweight_label(t.lightweight.into());
    ui.set_lightweight_state(
        if lightweight_enabled { t.enabled } else { t.disabled }.into(),
    );
    ui.set_footer_text(t.footer.into());
}

pub fn run() -> Result<(), slint::PlatformError> {
    let ui = MainWindow::new()?;
    let language_index = Rc::new(Cell::new(0usize));
    let weak = ui.as_weak();

    apply_language(&ui, 0, 0, false);

    {
        let weak = weak.clone();
        let language_index = language_index.clone();
        ui.on_navigate(move |page| {
            if let Some(ui) = weak.upgrade() {
                let index = language_index.get();
                let lightweight = ui.get_lightweight_enabled();
                ui.set_active_page(page.clamp(0, 3));
                apply_language(&ui, index, page, lightweight);
            }
        });
    }

    {
        let weak = weak.clone();
        let language_index = language_index.clone();
        ui.on_next_language(move || {
            let next = (language_index.get() + 1) % TRANSLATIONS.len();
            language_index.set(next);
            if let Some(ui) = weak.upgrade() {
                apply_language(
                    &ui,
                    next,
                    ui.get_active_page(),
                    ui.get_lightweight_enabled(),
                );
            }
        });
    }

    {
        let weak = weak.clone();
        let language_index = language_index.clone();
        ui.on_toggle_lightweight(move || {
            if let Some(ui) = weak.upgrade() {
                let enabled = !ui.get_lightweight_enabled();
                ui.set_lightweight_enabled(enabled);
                apply_language(
                    &ui,
                    language_index.get(),
                    ui.get_active_page(),
                    enabled,
                );
            }
        });
    }

    ui.run()
}

#[cfg(target_os = "android")]
#[unsafe(no_mangle)]
pub fn android_main(app: slint::android::AndroidApp) {
    slint::android::init(app).expect("Failed to initialize Slint on Android");
    if let Err(error) = run() {
        eprintln!("SPEKY could not start: {error}");
    }
}
