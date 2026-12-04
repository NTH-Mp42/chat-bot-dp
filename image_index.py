<!DOCTYPE html>
<html lang="vi">
<head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
    <script src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/dompurify@3.1.6/dist/purify.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
    <style>.katex-display{overflow-x:auto;overflow-y:hidden}</style>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Trợ lý ảo Trường Học</title>
    <!-- Tích hợp thư viện Marked để xử lý Markdown -->
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <style> 
        .tool-row { display: flex; gap: 10px; margin: 10px 20px 0; }
        .tool-row .map-button { margin: 0; width: auto; flex: 1; }

        .chat-images { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 8px; margin-top: 10px; }
        .chat-images figure, .gallery-grid figure { margin: 0; }
        .chat-images img, .gallery-grid img {
            width: 100%; aspect-ratio: 4 / 3; object-fit: cover; display: block;
            border-radius: 10px; border: 1px solid var(--border-color); cursor: zoom-in;
        }
        .chat-images figcaption, .gallery-grid figcaption { font-size: 11px; color: var(--text-secondary); margin-top: 3px; }

                
        /* ===== THƯ VIỆN ẢNH DẠNG THƯ MỤC ===== */
        .gallery-body {
            flex: 1;
            overflow: auto;
            padding: 20px;
            background: #f1f5f9;
        }

        .gallery-toolbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            margin-bottom: 18px;
            flex-wrap: wrap;
        }

        .gallery-breadcrumb {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 13px;
            color: var(--text-secondary);
            flex-wrap: wrap;
        }

        .gallery-breadcrumb button {
            padding: 0;
            background: none;
            color: var(--primary-color);
            font-size: 13px;
            font-weight: 600;
        }

        .gallery-breadcrumb button:hover {
            background: none;
            text-decoration: underline;
        }

        .gallery-back-btn {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 8px 12px;
            background: #ffffff;
            color: var(--text-main);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            font-size: 13px;
        }

        .gallery-back-btn:hover {
            background: #eff6ff;
            border-color: var(--primary-color);
        }

        .gallery-folder-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
            gap: 14px;
        }

        .gallery-folder {
            display: flex;
            align-items: center;
            gap: 14px;
            padding: 17px;
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 12px;
            cursor: pointer;
            text-align: left;
            color: var(--text-main);
            transition: all 0.2s;
            min-width: 0;
        }

        .gallery-folder:hover {
            border-color: var(--primary-color);
            background: #eff6ff;
            transform: translateY(-2px);
            box-shadow: 0 5px 14px rgba(15, 23, 42, 0.08);
        }

        .gallery-folder-icon {
            width: 48px;
            height: 48px;
            flex-shrink: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 11px;
            background: #fff7df;
            font-size: 28px;
        }

        .gallery-folder-info {
            min-width: 0;
            flex: 1;
        }

        .gallery-folder-info h4 {
            font-size: 14px;
            margin-bottom: 5px;
            line-height: 1.4;
            overflow-wrap: anywhere;
        }

        .gallery-folder-info p {
            font-size: 12px;
            color: var(--text-secondary);
        }

        .gallery-folder-arrow {
            color: #94a3b8;
            font-size: 20px;
        }

        .gallery-content-title {
            font-size: 17px;
            font-weight: 700;
            margin-bottom: 5px;
        }

        .gallery-content-subtitle {
            font-size: 12px;
            color: var(--text-secondary);
            margin-bottom: 18px;
        }

        .gallery-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
            gap: 12px;
        }

        .gallery-empty {
            padding: 35px 15px;
            text-align: center;
            color: var(--text-secondary);
            background: #ffffff;
            border: 1px dashed var(--border-color);
            border-radius: 12px;
        }

        @media (max-width: 480px) {
            .gallery-body {
                padding: 14px;
            }

            .gallery-folder-grid {
                grid-template-columns: 1fr;
            }

            .gallery-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
                gap: 9px;
            }
        }


        /* ===== TÀI LIỆU HỌC TẬP ===== */
        .documents-body {
            flex: 1;
            overflow: auto;
            padding: 18px;
            background: #f1f5f9;
        }

        .documents-list {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 12px;
        }

        .document-card {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 15px;
            transition: all 0.2s;
        }

        .document-card:hover {
            border-color: var(--primary-color);
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08);
        }

        .document-card h4 {
            margin: 0 0 6px;
            font-size: 15px;
            color: var(--text-main);
        }

        .document-card p {
            margin: 0 0 12px;
            font-size: 12px;
            line-height: 1.5;
            color: var(--text-secondary);
        }

        .document-link {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            text-decoration: none;
            padding: 9px 12px;
            border-radius: 8px;
            background: #eff6ff;
            color: var(--primary-color);
            border: 1px solid #bfdbfe;
            font-size: 13px;
            font-weight: 600;
        }

        .document-link:hover {
            background: #dbeafe;
        }

        :root {
            --bg-main: #f8fafc;
            --card-bg: #ffffff;
            --primary-color: #2563eb;
            --primary-hover: #1d4ed8;
            --text-main: #1e293b;
            --text-secondary: #64748b;
            --border-color: #e2e8f0;
            --bot-bubble-bg: #f1f5f9;
        }

        /* Toàn bộ tài liệu sử dụng border-box tránh vỡ layout */
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            color: var(--text-main);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;

            /* THÊM CÁC DÒNG NÀY ĐỂ ĐỔI ẢNH NỀN */
            background-image: url('snh.jpg'); 
            background-size: 100%;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }


        .chat-container {
            width: 100%;
            max-width: 1000px;
            height: 100vh; 
            max-height: 750px;
            min-height: 450px;
            
            /* THAY ĐỔI TẠI ĐÂY: Nền trong suốt 85% và bo viền mịn */
            background: rgba(255, 255, 255, 0); 
            backdrop-filter: blur(12px); 
            -webkit-backdrop-filter: blur(12px); /* Hỗ trợ trình duyệt Safari */
            
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.8); /* Bóng đổ mềm hơn */
            display: flex;
            flex-direction: column;
            border: 1px solid rgba(226, 232, 240, 0.1);
            overflow: hidden;
        }

        .chat-header {
            padding: 16px 20px;
            background: rgba(255, 255, 255, 0.85); /* Header trong suốt nhẹ */
            border-bottom: 1px solid var(--border-color);
            display: flex;
            align-items: center;
            gap: 15px;
            flex-shrink: 0; 
        }

        .school-avatar {
            width: 46px;
            height: 46px;
            border-radius: 50%;
            object-fit: cover;
            border: 2px solid var(--primary-color);
            background-color: #e2e8f0;
        }

        .header-info h3 {
            font-size: 16px;
            color: var(--text-main);
            font-weight: 700;
        }

        .header-info p {
            margin-top: 3px;
            font-size: 12px;
            color: var(--text-secondary);
        }

        .chat-box {
            flex: 1; 
            overflow-y: auto;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 14px;
            background-color: transparent; /* ĐỂ TRONG SUỐT để nhìn xuyên qua lớp kính mờ */
            scroll-behavior: smooth;
        }

        /* Tùy chỉnh thanh cuộn đẹp hơn */
        .chat-box::-webkit-scrollbar {
            width: 6px;
        }
        .chat-box::-webkit-scrollbar-track {
            background: transparent;
        }
        .chat-box::-webkit-scrollbar-thumb {
            background: #cbd5e1;
            border-radius: 3px;
        }

        .message {
            max-width: 85%;
            padding: 12px 16px;
            border-radius: 16px;
            font-size: 14px;
            line-height: 1.5;
            word-wrap: break-word;
            box-shadow: 0 1px 3px rgba(0,0,0,0.02);
        }

        /* Định dạng các thẻ HTML sinh ra từ Markdown bên trong bong bóng chat bot */
        .message p { margin-bottom: 8px; }
        .message p:last-child { margin-bottom: 0; }
        .message ul, .message ol { margin: 6px 0; padding-left: 20px; }

        .user {
            align-self: flex-end;
            background: var(--primary-color);
            color: white;
            border-bottom-right-radius: 4px;
        }

        .bot {
            align-self: flex-start;
            background: var(--bot-bubble-bg);
            color: var(--text-main);
            border-bottom-left-radius: 4px;
            border: 1px solid var(--border-color);
        }

        .citations {
            margin-top: 10px;
            padding-top: 10px;
            border-top: 1px dashed var(--border-color);
            font-size: 12px;
            color: var(--text-secondary);
        }
        .citations summary {
            cursor: pointer;
            font-weight: 600;
            color: var(--primary-color);
            outline: none;
        }
        .citation-item {
            margin-top: 6px;
            padding: 8px;
            background: #ffffff;
            border-radius: 6px;
            border: 1px solid var(--border-color);
        }
        .citation-item .src { font-weight: 600; color: var(--text-main); }
        .model-tag {
            margin-top: 6px;
            font-style: italic;
            font-size: 11px;
        }

        .input-area {
            padding: 16px 20px;
            background: rgba(255, 255, 255, 0.9); /* Vùng nhập liệu trong suốt nhẹ */
            border-top: 1px solid var(--border-color);
            display: flex;
            gap: 12px;
            align-items: center;
            flex-shrink: 0; 
        }

        input {
            flex: 1;
            padding: 12px 16px;
            border-radius: 10px;
            border: 1px solid var(--border-color);
            background: #f8fafc;
            color: var(--text-main);
            outline: none;
            font-size: 14px;
            transition: all 0.2s;
        }

        input:focus {
            border-color: var(--primary-color);
            background: #ffffff;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
        }

        input:disabled, button:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        button {
            padding: 12px 20px;
            background: var(--primary-color);
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            font-weight: 600;
            font-size: 14px;
            transition: background 0.2s, transform 0.1s;
        }

        button:hover:not(:disabled) {
            background: var(--primary-hover);
        }

        button:active:not(:disabled) {
            transform: scale(0.98);
        }

        .typing {
            display: flex;
            gap: 4px;
            padding: 12px 16px;
            background: var(--bot-bubble-bg);
            border-radius: 16px;
            border-bottom-left-radius: 4px;
            border: 1px solid var(--border-color);
            align-self: flex-start;
        }
        .typing span {
            width: 6px;
            height: 6px;
            background: var(--text-secondary);
            border-radius: 50%;
            animation: blink 1.4s infinite both;
        }
        .typing span:nth-child(2) { animation-delay: .2s; }
        .typing span:nth-child(3) { animation-delay: .4s; }
        @keyframes blink {
            0% { opacity: .2; }
            20% { opacity: 1; }
            100% { opacity: .2; }
        }


        /* ===== SƠ ĐỒ TRƯỜNG ===== */
        .map-button {
            margin: 10px 20px 0;
            width: calc(100% - 40px);
            background: rgba(255, 255, 255, 0.9);
            color: var(--primary-color);
            border: 1px solid var(--border-color);
            padding: 10px 14px;
            border-radius: 10px;
            cursor: pointer;
            font-weight: 600;
            font-size: 14px;
            transition: all 0.2s;
        }

        .map-button:hover {
            background: #eff6ff;
            border-color: var(--primary-color);
            transform: translateY(-1px);
        }

        /* ===== ADMIN STYLES ===== */
        /* Admin modal phủ đen, padding = 0 để dashboard tràn full màn hình */
        #adminDashboardModal {
            padding: 0 !important;
            background: rgba(0, 0, 0, 0.6);
            z-index: 2000;
        }

        .admin-login-modal-content {
            max-width: 440px;
            width: 92vw;
            background: #ffffff;
            border-radius: 16px;
            box-shadow: 0 24px 64px rgba(0, 0, 0, 0.4);
            overflow: hidden;
        }

        /* Full-screen dashboard */
        .admin-dashboard-content {
            width: 100vw;
            height: 100dvh;
            background: #ffffff;
            border-radius: 0;
            box-shadow: none;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }

        .admin-body {
            flex: 1;
            display: flex;
            overflow: hidden;
            min-height: 0;
        }

        /* ---- Sidebar ---- */
        .admin-sidebar {
            width: 300px;
            min-width: 260px;
            max-width: 360px;
            border-right: 1px solid var(--border-color);
            background: #f8fafc;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            flex-shrink: 0;
        }

        .admin-sidebar-inner {
            flex: 1;
            overflow-y: auto;
            padding: 14px;
            display: flex;
            flex-direction: column;
            gap: 14px;
        }

        .admin-sidebar-inner::-webkit-scrollbar { width: 5px; }
        .admin-sidebar-inner::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 3px; }

        /* ---- Main editor area ---- */
        .admin-main {
            flex: 1;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            background: #f1f5f9;
        }

        .admin-editor-wrapper {
            flex: 1;
            display: flex;
            flex-direction: column;
            background: #ffffff;
            overflow: hidden;
            margin: 12px;
            border-radius: 10px;
            border: 1px solid var(--border-color);
            box-shadow: 0 4px 16px rgba(0,0,0,0.06);
        }

        .admin-editor-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px 18px;
            background: #f8fafc;
            border-bottom: 1px solid var(--border-color);
            font-size: 13px;
            font-weight: 600;
            flex-shrink: 0;
            gap: 10px;
        }

        .admin-editor-filename {
            font-size: 14px;
            font-weight: 700;
            color: var(--primary-color);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            max-width: 340px;
        }

        /* Editor với line-numbers giả lập */
        .admin-editor-body {
            flex: 1;
            display: flex;
            overflow: hidden;
            min-height: 0;
            position: relative;
        }

        .admin-line-numbers {
            width: 52px;
            min-width: 52px;
            background: #f8fafc;
            border-right: 1px solid var(--border-color);
            color: #94a3b8;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 14px;
            line-height: 1.7;
            padding: 16px 0;
            text-align: right;
            user-select: none;
            overflow: hidden;
            flex-shrink: 0;
        }

        .admin-line-numbers span {
            display: block;
            padding-right: 10px;
            padding-left: 8px;
            font-size: 12px;
        }

        .admin-editor-textarea {
            flex: 1;
            padding: 16px 18px;
            border: none;
            outline: none;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 14.5px;
            line-height: 1.7;
            color: #1e293b;
            resize: none;
            background: #ffffff;
            white-space: pre;
            overflow: auto;
            tab-size: 4;
            -moz-tab-size: 4;
            caret-color: var(--primary-color);
        }

        .admin-editor-textarea::selection {
            background: rgba(37, 99, 235, 0.18);
        }

        .admin-editor-actions {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
            padding: 12px 18px;
            background: #f8fafc;
            border-top: 1px solid var(--border-color);
            flex-shrink: 0;
        }

        .admin-editor-stats {
            font-size: 12px;
            color: var(--text-secondary);
            font-family: 'Consolas', monospace;
        }

        /* Header của toàn bộ admin dashboard */
        .admin-dashboard-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 20px;
            height: 58px;
            min-height: 58px;
            background: #1e293b;
            color: #fff;
            flex-shrink: 0;
            gap: 12px;
        }

        .admin-dashboard-header-left {
            display: flex;
            align-items: center;
            gap: 14px;
            min-width: 0;
        }

        .admin-dashboard-header-title {
            font-size: 15px;
            font-weight: 700;
            color: #fff;
            white-space: nowrap;
        }

        .admin-dashboard-header-right {
            display: flex;
            align-items: center;
            gap: 8px;
            flex-shrink: 0;
        }

        .admin-status-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 3px 10px;
            background: rgba(22, 163, 74, 0.25);
            color: #bbf7d0;
            border: 1px solid rgba(22, 163, 74, 0.4);
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }

        .admin-btn-primary {
            background: var(--primary-color);
            color: #ffffff;
            border: none;
            padding: 8px 16px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 13px;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            transition: all 0.15s;
        }
        .admin-btn-primary:hover {
            background: var(--primary-hover);
        }

        .admin-btn-danger {
            background: #fee2e2;
            color: #dc2626;
            border: 1px solid #fecaca;
            padding: 7px 14px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 13px;
            cursor: pointer;
            transition: all 0.15s;
        }
        .admin-btn-danger:hover {
            background: #fecaca;
        }

        .admin-btn-outline {
            background: #ffffff;
            color: var(--text-main);
            border: 1px solid var(--border-color);
            padding: 7px 14px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 13px;
            cursor: pointer;
            transition: all 0.15s;
        }
        .admin-btn-outline:hover {
            background: #f1f5f9;
            border-color: #cbd5e1;
        }

        .admin-file-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 10px 12px;
            border-radius: 8px;
            border: 1px solid var(--border-color);
            background: #ffffff;
            cursor: pointer;
            transition: all 0.15s;
            font-size: 13px;
        }
        .admin-file-item:hover {
            border-color: var(--primary-color);
            background: #eff6ff;
        }
        .admin-file-item.active {
            border-color: var(--primary-color);
            background: #eff6ff;
            font-weight: 600;
            color: var(--primary-color);
        }

        .admin-upload-box {
            border: 2px dashed #cbd5e1;
            border-radius: 10px;
            padding: 14px;
            text-align: center;
            background: #f8fafc;
            cursor: pointer;
            transition: all 0.15s;
        }
        .admin-upload-box:hover {
            border-color: var(--primary-color);
            background: #eff6ff;
        }

        .admin-status-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 10px;
            background: #dcfce7;
            color: #166534;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }

        .admin-toast {
            position: fixed;
            bottom: 24px;
            right: 24px;
            padding: 12px 20px;
            border-radius: 10px;
            background: #1e293b;
            color: #ffffff;
            font-size: 14px;
            font-weight: 500;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            z-index: 2000;
            opacity: 0;
            transform: translateY(10px);
            transition: all 0.25s ease;
            pointer-events: none;
        }
        .admin-toast.show {
            opacity: 1;
            transform: translateY(0);
        }
        .admin-toast.success { background: #16a34a; }
        .admin-toast.error { background: #dc2626; }
        .admin-toast.info { background: #2563eb; }

        @media (max-width: 768px) {
            .admin-body { flex-direction: column; }
            .admin-sidebar { width: 100%; min-width: unset; max-width: unset; max-height: 220px; border-right: none; border-bottom: 1px solid var(--border-color); }
            .admin-line-numbers { display: none; }
            .admin-editor-filename { max-width: 160px; }
        }

        .map-modal {
            display: none;
            position: fixed;
            inset: 0;
            z-index: 1000;
            background: rgba(15, 23, 42, 0.78);
            align-items: center;
            justify-content: center;
            padding: 20px;
        }

        .map-modal.active {
            display: flex;
        }

        .map-modal-content {
            width: min(1100px, 96vw);
            height: min(88vh, 850px);
            background: white;
            border-radius: 16px;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.35);
        }

        .map-modal-header {
            min-height: 58px;
            padding: 12px 16px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            border-bottom: 1px solid var(--border-color);
            background: #ffffff;
        }

        .map-modal-title {
            font-size: 16px;
            font-weight: 700;
            color: var(--text-main);
        }

        .map-controls {
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .map-control {
            width: 36px;
            height: 36px;
            padding: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            background: #f8fafc;
            color: var(--text-main);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            font-size: 17px;
        }

        .map-control:hover {
            background: #eff6ff;
            color: var(--primary-color);
        }

        .map-download {
            width: auto;
            padding: 0 12px;
            font-size: 13px;
        }

        .map-close {
            background: #fee2e2;
            color: #b91c1c;
            border: none;
        }

        .map-close:hover {
            background: #fecaca;
            color: #991b1b;
        }

        .map-viewer {
            flex: 1;
            overflow: auto;
            background: #e2e8f0;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            cursor: grab;
        }

        .map-viewer:active {
            cursor: grabbing;
        }

        .map-image {
            max-width: 100%;
            max-height: 100%;
            width: auto;
            height: auto;
            object-fit: contain;
            transform-origin: center center;
            transition: transform 0.15s ease;
            user-select: none;
            -webkit-user-drag: none;
        }

        .map-hint {
            text-align: center;
            font-size: 12px;
            color: var(--text-secondary);
            padding: 8px 12px;
            border-top: 1px solid var(--border-color);
            background: #ffffff;
        }



        /* ===== LIGHTBOX: phóng to / thu nhỏ / kéo ảnh ===== */
        #imgModal .map-modal-title { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
        #imgModal .map-controls { flex-shrink: 0; }
        .zoom-level { min-width: 46px; text-align: center; font-size: 12px; color: var(--text-secondary); }
        .zoom-viewer {
            flex: 1;
            min-height: 0;
            overflow: hidden;
            background: #e2e8f0;
            display: flex;
            align-items: center;
            justify-content: center;
            touch-action: none;      /* để tự xử lý kéo / chụm ngón */
            user-select: none;
            cursor: zoom-in;
        }
        .zoom-viewer.zoomed { cursor: grab; }
        .zoom-viewer.zoomed:active { cursor: grabbing; }
        .zoom-image {
            max-width: 100%;
            max-height: 100%;
            width: auto;
            height: auto;
            object-fit: contain;
            transform-origin: center center;
            will-change: transform;
            pointer-events: none;
            -webkit-user-drag: none;
        }

        /* Tối ưu hóa hiển thị trên thiết bị di động nhỏ dưới 480px */
        @media (max-width: 480px) {
            body { background-color: var(--card-bg); }
            .chat-container {
                height: 100vh;
                max-height: 100vh;
                min-height: 100vh;
                border: none;
                border-radius: 0;
            }
        }
    </style>
</head>
<body>

    <div class="chat-container">
        <div class="chat-header">
            <img src="anh2.jpg" alt="Ảnh trường học" class="school-avatar" onerror="this.style.display='none'">
            <div class="header-info">
                <h3>Trợ lý ảo Trường Học</h3>
                <p>Luôn sẵn sàng giải đáp thắc mắc của bạn</p>
            </div>
        </div>

        <div class="tool-row">
            <button class="map-button" onclick="openGallery()">🖼️ Thông tin trường THPT Hoài Đức A</button>
            <button class="map-button" onclick="openDocuments()">📚 Tài liệu học tập</button>
            <button class="map-button" onclick="openAdminModal()">⚙️ Quản trị</button>
        </div>

        <!-- Modal thư viện ảnh -->
        <div id="galleryModal" class="map-modal" onclick="if (event.target === this) closeGallery()">
            <div class="map-modal-content">
                <div class="map-modal-header">
                    <div class="map-modal-title">🖼️ Thông tin trường THPT Hoài Đức A</div>
                    <div class="map-controls">
                        <button class="map-control map-close" onclick="closeGallery()" title="Đóng">✕</button>
                    </div>
                </div>
                <div class="gallery-body" id="galleryBody">Đang tải...</div>
            </div>
        </div>

        <!-- Modal tài liệu học tập -->
        <div id="documentsModal" class="map-modal" onclick="if (event.target === this) closeDocuments()">
            <div class="map-modal-content">
                <div class="map-modal-header">
                    <div class="map-modal-title">📚 Tài liệu học tập</div>
                    <div class="map-controls">
                        <button class="map-control map-close" onclick="closeDocuments()" title="Đóng">✕</button>
                    </div>
                </div>

                <div class="documents-body">
                    <div class="documents-list">
                        <div class="document-card">
                            <h4>🎯 HSA</h4>
                            <p>Tài liệu ôn thi HSA.</p>
                            <a class="document-link"
                               href="https://drive.google.com/drive/folders/1zoycKKhZ4zcamt6gHgr0McQDqyhGsK8R"
                               target="_blank" rel="noopener noreferrer">
                                📂 Mở tài liệu HSA
                            </a>
                        </div>

                        <div class="document-card">
                            <h4>🏆 HSG</h4>
                            <p>Tài liệu ôn thi học sinh giỏi.</p>
                            <a class="document-link"
                               href="https://drive.google.com/drive/folders/1vLXmHPJ01UPsvusGaRzx9byFqPVERw1D"
                               target="_blank" rel="noopener noreferrer">
                                📂 Mở tài liệu HSG
                            </a>
                        </div>

                        <div class="document-card">
                            <h4>📖 THPT</h4>
                            <p>Tài liệu học tập THPT.</p>
                            <a class="document-link"
                               href="https://drive.google.com/drive/folders/1-qWzBe3F3sF-i5D_8oMtdB1rFd7sE_Il"
                               target="_blank" rel="noopener noreferrer">
                                📂 Mở tài liệu THPT
                            </a>
                        </div>

                        <div class="document-card">
                            <h4>🧠 TSA</h4>
                            <p>Tài liệu ôn thi TSA.</p>
                            <a class="document-link"
                               href="https://drive.google.com/drive/folders/1Wnwz2WtHvwG0_GDkjeUOrNGKZfO-mgyr"
                               target="_blank" rel="noopener noreferrer">
                                📂 Mở tài liệu TSA
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Modal đăng nhập Admin -->
        <div id="adminLoginModal" class="map-modal" onclick="if (event.target === this) closeAdminLogin()">
            <div class="admin-login-modal-content">
                <div class="map-modal-header">
                    <div class="map-modal-title">🔐 Đăng nhập Quản trị viên</div>
                    <div class="map-controls">
                        <button class="map-control map-close" onclick="closeAdminLogin()" title="Đóng">✕</button>
                    </div>
                </div>
                <div style="padding: 24px;">
                    <p style="font-size: 13px; color: var(--text-secondary); margin-bottom: 16px;">
                        Đăng nhập để xem, chỉnh sửa các tệp dữ liệu trong thư mục <code>data/</code>, tải tệp tài liệu mới lên máy chủ và đồng bộ vector cho Chatbot.
                    </p>
                    <div id="adminLoginError" style="display:none; padding: 10px 14px; background: #fee2e2; color: #b91c1c; border-radius: 8px; font-size: 13px; margin-bottom: 14px;"></div>
                    <div style="display: flex; flex-direction: column; gap: 12px;">
                        <div>
                            <label style="font-size: 13px; font-weight: 600; display: block; margin-bottom: 5px;">Tài khoản</label>
                            <input type="text" id="adminUsername" placeholder="Tài khoản admin (mặc định: admin)..." style="width: 100%; padding: 10px 12px; border: 1px solid var(--border-color); border-radius: 8px; font-size: 14px; outline: none;">
                        </div>
                        <div>
                            <label style="font-size: 13px; font-weight: 600; display: block; margin-bottom: 5px;">Mật khẩu</label>
                            <input type="password" id="adminPassword" placeholder="Mật khẩu admin (mặc định: admin123)..." onkeypress="if (event.key === 'Enter') handleAdminLogin()" style="width: 100%; padding: 10px 12px; border: 1px solid var(--border-color); border-radius: 8px; font-size: 14px; outline: none;">
                        </div>
                        <button id="adminLoginSubmitBtn" class="admin-btn-primary" onclick="handleAdminLogin()" style="justify-content: center; padding: 12px; margin-top: 6px; font-size: 14px;">
                            🔓 Đăng nhập
                        </button>
                    </div>
                </div>
            </div>
        </div>

        <!-- Modal Bảng điều khiển Quản trị dữ liệu (Full-screen) -->
        <div id="adminDashboardModal" class="map-modal">
            <div class="admin-dashboard-content">

                <!-- Header tối màu nổi bật -->
                <div class="admin-dashboard-header">
                    <div class="admin-dashboard-header-left">
                        <span style="font-size: 20px;">⚙️</span>
                        <span class="admin-dashboard-header-title">Quản trị dữ liệu Chatbot</span>
                        <span class="admin-status-badge" id="adminChunksBadge">⚡ Chunks: 0</span>
                    </div>
                    <div class="admin-dashboard-header-right">
                        <button class="admin-btn-outline" onclick="triggerReindex()" style="color:#e2e8f0; border-color:#475569; background:#334155; font-size:13px;" title="Đồng bộ lại vector database">🔄 Đồng bộ RAG</button>
                        <button class="admin-btn-danger" onclick="handleAdminLogout()" style="font-size:13px;">🚪 Đăng xuất</button>
                        <button onclick="closeAdminDashboard()" title="Đóng (Esc)" style="width:36px; height:36px; border-radius:8px; border:none; background:#475569; color:#e2e8f0; font-size:18px; cursor:pointer; display:flex; align-items:center; justify-content:center; transition:background 0.15s;" onmouseover="this.style.background='#dc2626'" onmouseout="this.style.background='#475569'">✕</button>
                    </div>
                </div>

                <div class="admin-body">
                    <!-- Sidebar: Danh sách tệp & Upload -->
                    <div class="admin-sidebar">
                        <div class="admin-sidebar-inner">
                            <!-- Files list -->
                            <div>
                                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                                    <h4 style="font-size: 13px; font-weight: 700; color: #475569; text-transform: uppercase; letter-spacing: 0.05em;">📁 Tệp trong data/</h4>
                                    <span id="adminFilesCount" style="font-size: 12px; background: #e2e8f0; color: #475569; padding: 2px 8px; border-radius: 10px; font-weight: 600;">0</span>
                                </div>
                                <div id="adminFilesList" style="display: flex; flex-direction: column; gap: 6px;">
                                    <div style="font-size:12px; color:#94a3b8; padding: 8px;">Đang tải...</div>
                                </div>
                            </div>

                            <!-- Upload box -->
                            <div style="border-top: 1px solid var(--border-color); padding-top: 14px;">
                                <h4 style="font-size: 13px; font-weight: 700; color: #475569; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px;">📤 Tải lên tệp mới</h4>
                                <div class="admin-upload-box" onclick="document.getElementById('adminFileInput').click()" id="uploadDropZone">
                                    <input type="file" id="adminFileInput" accept=".txt,.pdf" style="display:none;" onchange="handleAdminFileUpload(event)">
                                    <div style="font-size: 28px; margin-bottom: 6px;">📄</div>
                                    <div style="font-size: 13px; font-weight: 700; color: var(--primary-color);">Bấm để chọn tệp</div>
                                    <div style="font-size: 11px; color: var(--text-secondary); margin-top: 4px;">Hỗ trợ .txt và .pdf</div>
                                </div>
                                <div id="uploadStatusText" style="font-size: 12px; margin-top: 8px; text-align: center; color: var(--text-secondary);"></div>
                            </div>
                        </div>
                    </div>

                    <!-- Main Editor -->
                    <div class="admin-main">
                        <div class="admin-editor-wrapper">
                            <!-- Editor header -->
                            <div class="admin-editor-header">
                                <div style="display: flex; align-items: center; gap: 10px; min-width: 0;">
                                    <span style="font-size:16px;">📝</span>
                                    <span id="adminCurrentFileName" class="admin-editor-filename">Chưa chọn tệp</span>
                                    <span id="adminFileMetaInfo" style="font-size: 11px; color: var(--text-secondary); font-weight: 400; white-space: nowrap;"></span>
                                </div>
                                <div style="display: flex; align-items: center; gap: 8px; flex-shrink: 0;">
                                    <span style="font-size:11px; color:#94a3b8;">Ctrl+S để lưu</span>
                                    <button id="adminDeleteFileBtn" class="admin-btn-danger" onclick="handleAdminDeleteCurrentFile()" style="display:none; font-size:12px; padding:5px 12px;">🗑️ Xóa</button>
                                </div>
                            </div>

                            <!-- Editor body: line numbers + textarea -->
                            <div class="admin-editor-body">
                                <div class="admin-line-numbers" id="adminLineNumbers"><span>1</span></div>
                                <textarea
                                    id="adminFileContent"
                                    class="admin-editor-textarea"
                                    placeholder="Chọn một tệp .txt từ danh sách bên trái để xem và chỉnh sửa..."
                                    spellcheck="false"
                                    oninput="updateEditorStats(); syncLineNumbers();"
                                    onscroll="syncLineNumbersScroll();"
                                    onkeydown="handleEditorKeydown(event);"
                                ></textarea>
                            </div>

                            <!-- Editor footer -->
                            <div class="admin-editor-actions">
                                <div class="admin-editor-stats" id="adminEditorStats">0 ký tự · 0 dòng</div>
                                <button id="adminSaveFileBtn" class="admin-btn-primary" onclick="handleAdminSaveFile()" style="padding: 10px 22px; font-size: 14px;">💾 Lưu và Cập nhật vào Bot</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Toast thông báo -->
        <div id="adminToast" class="admin-toast"></div>


        <!-- Xem ảnh phóng to (dùng chung cho chat, thư viện ảnh, sơ đồ trường) -->
        <div id="imgModal" class="map-modal" onclick="if (event.target === this) closeImage()">
            <div class="map-modal-content">
                <div class="map-modal-header">
                    <div class="map-modal-title" id="imgModalTitle"></div>
                    <div class="map-controls">
                        <button class="map-control" onclick="zoomImage(1 / 1.25)" title="Thu nhỏ (-)">−</button>
                        <span class="zoom-level" id="zoomLevel">100%</span>
                        <button class="map-control" onclick="zoomImage(1.25)" title="Phóng to (+)">+</button>
                        <button class="map-control" onclick="resetZoom()" title="Vừa khung (0)">↺</button>
                        <button class="map-control" onclick="downloadImage()" title="Tải ảnh về">⬇</button>
                        <button class="map-control map-close" onclick="closeImage()" title="Đóng">✕</button>
                    </div>
                </div>
                <div class="zoom-viewer" id="zoomViewer">
                    <img id="imgModalImg" class="zoom-image" src="" alt="" draggable="false">
                </div>
                <div class="map-hint">Cuộn chuột hoặc chụm hai ngón để phóng to · kéo để di chuyển · nhấp đúp để phóng nhanh</div>
            </div>
        </div>

        <div id="chatBox" class="chat-box">
            <div class="message bot">Chào bạn! Tôi có thể giúp gì cho bạn về thông tin của nhà trường hôm nay?</div>
        </div>


        <div class="input-area">
            <input type="text" id="queryInput" placeholder="Nhập câu hỏi của bạn tại đây..." onkeypress="handleKeyPress(event)">
            <button id="sendBtn" onclick="sendMessage()">Gửi</button>
        </div>
    </div>

    <script>

    function escapeHtml(s) {
        return String(s || "").replace(/[&<>"']/g, c =>
            ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    }

    function renderImages(images) {
        if (!images || images.length === 0) return "";
        return '<div class="chat-images">' + images.map(i => `
            <figure>
                <img src="${i.url}" alt="${escapeHtml(i.title)}" data-full="${i.url}" loading="lazy" onerror="console.warn('Không tải được ảnh:', this.src)">
                <figcaption>${escapeHtml(i.title)}</figcaption>
            </figure>`).join("") + "</div>";
    }


    // Một listener cho mọi ảnh (trong chat lẫn thư viện)
    document.addEventListener("click", e => {
        const el = e.target.closest("[data-full]");
        if (el) openImage(el.dataset.full, el.alt);
    });

    // ===== LIGHTBOX: phóng to / thu nhỏ / kéo ảnh =====
    const Z_MIN = 1, Z_MAX = 6;
    const zoom = { s: 1, x: 0, y: 0 };
    const activePointers = new Map();
    let lastPinchDist = 0, lastPinchMid = null;
    let currentImage = { url: "", title: "" };

    const zoomViewerEl = () => document.getElementById("zoomViewer");
    const zoomImgEl = () => document.getElementById("imgModalImg");

    // Toạ độ tương đối so với tâm khung xem
    function viewerPoint(clientX, clientY) {
        const r = zoomViewerEl().getBoundingClientRect();
        return { x: clientX - (r.left + r.width / 2), y: clientY - (r.top + r.height / 2) };
    }

    function applyZoom(animate) {
        const viewer = zoomViewerEl(), img = zoomImgEl();
        // Không cho kéo ảnh ra khỏi khung
        const maxX = Math.max(0, (img.offsetWidth * zoom.s - viewer.clientWidth) / 2);
        const maxY = Math.max(0, (img.offsetHeight * zoom.s - viewer.clientHeight) / 2);
        zoom.x = Math.min(maxX, Math.max(-maxX, zoom.x));
        zoom.y = Math.min(maxY, Math.max(-maxY, zoom.y));
        img.style.transition = animate ? "transform 0.15s ease" : "none";
        img.style.transform = `translate(${zoom.x}px, ${zoom.y}px) scale(${zoom.s})`;
        viewer.classList.toggle("zoomed", zoom.s > 1.001);
        document.getElementById("zoomLevel").textContent = Math.round(zoom.s * 100) + "%";
    }

    // Phóng/thu quanh điểm (cx, cy) để điểm đó đứng yên dưới con trỏ
    function zoomAt(factor, cx = 0, cy = 0, animate = true) {
        const next = Math.min(Z_MAX, Math.max(Z_MIN, zoom.s * factor));
        const k = next / zoom.s;
        zoom.x = cx - k * (cx - zoom.x);
        zoom.y = cy - k * (cy - zoom.y);
        zoom.s = next;
        applyZoom(animate);
    }

    function zoomImage(factor) { zoomAt(factor); }
    function resetZoom() { zoom.s = 1; zoom.x = 0; zoom.y = 0; applyZoom(true); }

    function openImage(url, title) {
        const img = zoomImgEl();
        currentImage = { url, title: title || "" };
        img.src = url;
        img.alt = title || "";
        document.getElementById("imgModalTitle").textContent = title || "";
        zoom.s = 1; zoom.x = 0; zoom.y = 0;
        applyZoom(false);
        document.getElementById("imgModal").classList.add("active");
    }
    function closeImage() { document.getElementById("imgModal").classList.remove("active"); }

    function downloadImage() {
        if (!currentImage.url) return;
        let name = currentImage.url.split("?")[0].split("/").pop() || "anh.jpg";
        try { name = decodeURIComponent(name); } catch (_) {}
        const link = document.createElement("a");
        link.href = currentImage.url;
        link.download = name;
        document.body.appendChild(link);
        link.click();
        link.remove();
    }

    (function initZoomGestures() {
        const viewer = zoomViewerEl();

        // Con lăn chuột / touchpad
        viewer.addEventListener("wheel", e => {
            e.preventDefault();
            const dy = e.deltaMode === 1 ? e.deltaY * 33 : e.deltaY;
            const p = viewerPoint(e.clientX, e.clientY);
            zoomAt(Math.exp(-dy * 0.002), p.x, p.y, false);
        }, { passive: false });

        // Kéo (1 ngón/chuột) và chụm (2 ngón)
        viewer.addEventListener("pointerdown", e => {
            viewer.setPointerCapture(e.pointerId);
            activePointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
            lastPinchDist = 0;
        });
        viewer.addEventListener("pointermove", e => {
            const prev = activePointers.get(e.pointerId);
            if (!prev) return;
            activePointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
            if (activePointers.size === 1) {
                if (zoom.s > 1) {
                    zoom.x += e.clientX - prev.x;
                    zoom.y += e.clientY - prev.y;
                    applyZoom(false);
                }
            } else if (activePointers.size === 2) {
                const [a, b] = [...activePointers.values()];
                const dist = Math.hypot(a.x - b.x, a.y - b.y);
                const mid = viewerPoint((a.x + b.x) / 2, (a.y + b.y) / 2);
                if (lastPinchDist && dist) {
                    zoom.x += mid.x - lastPinchMid.x;
                    zoom.y += mid.y - lastPinchMid.y;
                    zoomAt(dist / lastPinchDist, mid.x, mid.y, false);
                }
                lastPinchDist = dist;
                lastPinchMid = mid;
            }
        });
        const endPointer = e => { activePointers.delete(e.pointerId); lastPinchDist = 0; };
        viewer.addEventListener("pointerup", endPointer);
        viewer.addEventListener("pointercancel", endPointer);

        // Nhấp đúp: phóng nhanh / quay về vừa khung
        viewer.addEventListener("dblclick", e => {
            if (zoom.s > 1.001) resetZoom();
            else { const p = viewerPoint(e.clientX, e.clientY); zoomAt(2.5, p.x, p.y); }
        });

        window.addEventListener("resize", () => applyZoom(false));
    })();

    

// ===== THƯ VIỆN ẢNH DẠNG THƯ MỤC =====

let galleryGroups = [];
let currentGalleryIndex = null;

// Tạo lưới ảnh dùng chung
function renderGalleryImages(images) {
    if (!images || images.length === 0) {
        return `
            <div class="gallery-empty">
                <div style="font-size:36px;margin-bottom:10px">🖼️</div>
                <p>Thư mục này hiện chưa có hình ảnh.</p>
            </div>
        `;
    }

    return `
        <div class="gallery-grid">
            ${images.map(i => `
                <figure>
                    <img
                        src="${escapeHtml(i.url)}"
                        alt="${escapeHtml(i.title)}"
                        data-full="${escapeHtml(i.url)}"
                        loading="lazy"
                        onerror="this.style.opacity='0.3';console.warn('Không tải được ảnh:', this.src)"
                    >
                    <figcaption>${escapeHtml(i.title)}</figcaption>
                </figure>
            `).join("")}
        </div>
    `;
}

// Hiển thị danh sách category
function renderGalleryFolders() {
    const body = document.getElementById("galleryBody");

    currentGalleryIndex = null;

    body.innerHTML = `
        <div class="gallery-toolbar">
            <div class="gallery-breadcrumb">
                <span>🏠</span>
                <strong>Thư viện ảnh</strong>
            </div>
            <span style="font-size:12px;color:var(--text-secondary)">
                ${galleryGroups.length} danh mục
            </span>
        </div>

        <div class="gallery-folder-grid">
            ${galleryGroups.map((g, index) => `
                <button class="gallery-folder"
                        type="button"
                        data-gallery-index="${index}">
                    <div class="gallery-folder-icon">📁</div>
                    <div class="gallery-folder-info">
                        <h4>${escapeHtml(g.label)}</h4>
                        <p>${Array.isArray(g.images) ? g.images.length : 0} hình ảnh</p>
                    </div>
                    <span class="gallery-folder-arrow">›</span>
                </button>
            `).join("")}
        </div>
    `;

    body.onclick = function(e) {
        const folder = e.target.closest("[data-gallery-index]");
        if (!folder) return;

        const index = Number(folder.dataset.galleryIndex);

        if (Number.isInteger(index) && galleryGroups[index]) {
            openGalleryFolder(index);
        }
    };
}

// Mở một category
function openGalleryFolder(index) {
    const body = document.getElementById("galleryBody");
    const group = galleryGroups[index];

    if (!group) return;

    currentGalleryIndex = index;

    const images = Array.isArray(group.images) ? group.images : [];
    const folders = Array.isArray(group.folders) ? group.folders : [];

    // Xác định ảnh nằm trực tiếp trong category,
    // không thuộc folder con nào.
    const folderImageUrls = new Set(
        folders.flatMap(f =>
            Array.isArray(f.images) ? f.images.map(i => i.url) : []
        )
    );

    const rootImages = images.filter(
        i => !folderImageUrls.has(i.url)
    );

    body.innerHTML = `
        <div class="gallery-toolbar">
            <div class="gallery-breadcrumb">
                <button type="button" id="galleryHomeBtn">
                    🏠 Thư viện ảnh
                </button>
                <span>›</span>
                <strong>${escapeHtml(group.label)}</strong>
            </div>

            <button class="gallery-back-btn" id="galleryBackBtn">
                ← Quay lại
            </button>
        </div>

        <div class="gallery-content-title">
            ${escapeHtml(group.label)}
        </div>

        ${folders.length > 0 ? `
            <div class="gallery-content-subtitle">
                ${folders.length} thư mục con
            </div>

            <div class="gallery-folder-grid">
                ${folders.map((f, folderIndex) => `
                    <button class="gallery-folder"
                            type="button"
                            data-gallery-folder="${folderIndex}">
                        <div class="gallery-folder-icon">📁</div>
                        <div class="gallery-folder-info">
                            <h4>${escapeHtml(f.label)}</h4>
                            <p>${Array.isArray(f.images) ? f.images.length : 0} hình ảnh</p>
                        </div>
                        <span class="gallery-folder-arrow">›</span>
                    </button>
                `).join("")}
            </div>
        ` : ""}

        ${rootImages.length > 0 ? `
            <div class="gallery-content-title" style="margin-top:20px">
                Hình ảnh
            </div>
            ${renderGalleryImages(rootImages)}
        ` : ""}

        ${folders.length === 0 && rootImages.length === 0 ? `
            <div class="gallery-empty">Chưa có hình ảnh trong danh mục này.</div>
        ` : ""}
    `;

    document.getElementById("galleryBackBtn").onclick =
        renderGalleryFolders;

    document.getElementById("galleryHomeBtn").onclick =
        renderGalleryFolders;

    body.onclick = function(e) {
        const folder = e.target.closest("[data-gallery-folder]");
        if (!folder) return;

        const folderIndex = Number(folder.dataset.galleryFolder);

        if (Number.isInteger(folderIndex) && folders[folderIndex]) {
            openGallerySubfolder(index, folderIndex);
        }
    };
}

// Mở folder con
function openGallerySubfolder(categoryIndex, folderIndex) {
    const body = document.getElementById("galleryBody");
    const group = galleryGroups[categoryIndex];

    if (!group || !Array.isArray(group.folders)) return;

    const folder = group.folders[folderIndex];
    if (!folder) return;

    const images = Array.isArray(folder.images) ? folder.images : [];

    body.innerHTML = `
        <div class="gallery-toolbar">
            <div class="gallery-breadcrumb">
                <button type="button" id="galleryHomeBtn">
                    🏠 Thư viện ảnh
                </button>
                <span>›</span>
                <button type="button" id="galleryCategoryBtn">
                    ${escapeHtml(group.label)}
                </button>
                <span>›</span>
                <strong>${escapeHtml(folder.label)}</strong>
            </div>

            <button class="gallery-back-btn" id="galleryBackBtn">
                ← Quay lại
            </button>
        </div>

        <div class="gallery-content-title">
            ${escapeHtml(folder.label)}
        </div>

        <div class="gallery-content-subtitle">
            ${images.length} hình ảnh trong thư mục
        </div>

        ${renderGalleryImages(images)}
    `;

    document.getElementById("galleryBackBtn").onclick =
        () => openGalleryFolder(categoryIndex);

    document.getElementById("galleryCategoryBtn").onclick =
        () => openGalleryFolder(categoryIndex);

    document.getElementById("galleryHomeBtn").onclick =
        renderGalleryFolders;
}

function openGalleryFolder(index) {
    const body = document.getElementById("galleryBody");
    const group = galleryGroups[index];

    if (!group) return;

    currentGalleryIndex = index;

    const images = Array.isArray(group.images) ? group.images : [];

    body.innerHTML = `
        <div class="gallery-toolbar">
            <div class="gallery-breadcrumb">
                <button type="button" id="galleryHomeBtn">
                    🏠 Thư viện ảnh
                </button>
                <span>›</span>
                <strong>${escapeHtml(group.label)}</strong>
            </div>

            <button class="gallery-back-btn" id="galleryBackBtn">
                ← Quay lại
            </button>
        </div>

        <div class="gallery-content-title">
            ${escapeHtml(group.label)}
        </div>

        <div class="gallery-content-subtitle">
            ${images.length} hình ảnh trong thư mục này
        </div>

        ${images.length > 0 ? `
            <div class="gallery-grid">
                ${images.map(i => `
                    <figure>
                        <img
                            src="${escapeHtml(i.url)}"
                            alt="${escapeHtml(i.title)}"
                            data-full="${escapeHtml(i.url)}"
                            loading="lazy"
                            onerror="this.style.opacity='0.3';console.warn('Không tải được ảnh:', this.src)"
                        >
                        <figcaption>
                            ${escapeHtml(i.title)}
                        </figcaption>
                    </figure>
                `).join("")}
            </div>
        ` : `
            <div class="gallery-empty">
                <div style="font-size:36px;margin-bottom:10px">🖼️</div>
                <p>Thư mục này hiện chưa có hình ảnh.</p>
            </div>
        `}
    `;

    // Nút quay về danh sách thư mục
    document.getElementById("galleryBackBtn").onclick =
        renderGalleryFolders;

    document.getElementById("galleryHomeBtn").onclick =
        renderGalleryFolders;
}

    // Mở thư viện ảnh
    async function openGallery() {
        const body = document.getElementById("galleryBody");

        document.getElementById("galleryModal").classList.add("active");
        document.body.style.overflow = "hidden";

        // Nếu dữ liệu đã tải, không cần gọi API lại
        if (body.dataset.loaded === "1") {
            renderGalleryFolders();
            return;
        }

        body.innerHTML = `
            <div style="text-align:center;padding:40px;color:var(--text-secondary)">
                ⏳ Đang tải thư viện ảnh...
            </div>
        `;

        try {
            const res = await fetch("/api/images");

            if (!res.ok) {
                throw new Error(`HTTP ${res.status}`);
            }

            const groups = await res.json();

            console.log("[gallery] /api/images ->", groups);

            if (!Array.isArray(groups)) {
                throw new Error("Dữ liệu thư viện ảnh không hợp lệ.");
            }

            galleryGroups = groups;

            body.dataset.loaded = "1";

            if (galleryGroups.length === 0) {
                body.innerHTML = `
                    <div class="gallery-empty">
                        Chưa có ảnh nào được nạp.
                    </div>
                `;
                return;
            }

            renderGalleryFolders();

        } catch (err) {
            console.error("[gallery] lỗi:", err);

            body.innerHTML = `
                <div class="gallery-empty">
                    ❌ Không tải được thư viện ảnh.
                    <p style="margin-top:8px;font-size:12px">
                        ${escapeHtml(err.message)}
                    </p>
                    <button onclick="openGallery()" style="margin-top:14px">
                        Thử lại
                    </button>
                </div>
            `;
        }
    }


    function openDocuments() {
        document.getElementById("documentsModal").classList.add("active");
        document.body.style.overflow = "hidden";
    }

    function closeDocuments() {
        document.getElementById("documentsModal").classList.remove("active");
        document.body.style.overflow = "";
    }

    function closeGallery() {
        document.getElementById("galleryModal").classList.remove("active");
        document.body.style.overflow = "";
    }

    /* ===== ADMIN JS LOGIC ===== */
    let currentSelectedAdminFile = null;

    function showAdminToast(msg, type = 'success') {
        const toast = document.getElementById('adminToast');
        if (!toast) return;
        toast.textContent = msg;
        toast.className = `admin-toast show ${type}`;
        setTimeout(() => {
            toast.className = 'admin-toast';
        }, 3500);
    }

    function getAdminToken() {
        return localStorage.getItem('hda_admin_token') || '';
    }

    function openAdminModal() {
        const token = getAdminToken();
        if (!token) {
            document.getElementById('adminLoginModal').classList.add('active');
            document.getElementById('adminUsername').focus();
        } else {
            openAdminDashboard();
        }
    }

    function closeAdminLogin() {
        document.getElementById('adminLoginModal').classList.remove('active');
    }

    function openAdminDashboard() {
        document.getElementById('adminLoginModal').classList.remove('active');
        document.getElementById('adminDashboardModal').classList.add('active');
        loadAdminStatus();
        loadAdminFiles();
    }

    function closeAdminDashboard() {
        document.getElementById('adminDashboardModal').classList.remove('active');
    }

    async function handleAdminLogin() {
        const u = document.getElementById('adminUsername').value.trim();
        const p = document.getElementById('adminPassword').value.trim();
        const errBox = document.getElementById('adminLoginError');
        const btn = document.getElementById('adminLoginSubmitBtn');
        errBox.style.display = 'none';

        if (!u || !p) {
            errBox.textContent = 'Vui lòng nhập đầy đủ tài khoản và mật khẩu.';
            errBox.style.display = 'block';
            return;
        }

        btn.disabled = true;
        btn.textContent = 'Đang kiểm tra...';
        try {
            const res = await fetch('/api/admin/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username: u, password: p })
            });
            const data = await res.json();
            if (!res.ok) {
                throw new Error(data.detail || 'Đăng nhập thất bại');
            }
            localStorage.setItem('hda_admin_token', data.token);
            showAdminToast('Đăng nhập quản trị thành công!', 'success');
            openAdminDashboard();
        } catch (err) {
            errBox.textContent = err.message;
            errBox.style.display = 'block';
        } finally {
            btn.disabled = false;
            btn.textContent = '🔓 Đăng nhập';
        }
    }

    async function handleAdminLogout() {
        const token = getAdminToken();
        try {
            await fetch('/api/admin/logout', {
                method: 'POST',
                headers: { 'Authorization': `Bearer ${token}` }
            });
        } catch (_) {}
        localStorage.removeItem('hda_admin_token');
        closeAdminDashboard();
        showAdminToast('Đã đăng xuất tài khoản quản trị.', 'info');
    }

    async function loadAdminStatus() {
        const token = getAdminToken();
        try {
            const res = await fetch('/api/admin/status', {
                headers: { 'Authorization': `Bearer ${token}` }
            });
            if (res.status === 401) {
                localStorage.removeItem('hda_admin_token');
                closeAdminDashboard();
                openAdminModal();
                return;
            }
            const data = await res.json();
            document.getElementById('adminChunksBadge').textContent = `⚡ Chunks: ${data.chunks_loaded || 0}`;
        } catch (e) {
            console.error('Lỗi tải status admin:', e);
        }
    }

    async function loadAdminFiles() {
        const token = getAdminToken();
        const listEl = document.getElementById('adminFilesList');
        listEl.innerHTML = '<div style="font-size:12px; color:#64748b;">Đang tải danh sách...</div>';
        try {
            const res = await fetch('/api/admin/files', {
                headers: { 'Authorization': `Bearer ${token}` }
            });
            if (res.status === 401) {
                localStorage.removeItem('hda_admin_token');
                closeAdminDashboard();
                openAdminModal();
                return;
            }
            const data = await res.json();
            const files = data.files || [];
            document.getElementById('adminFilesCount').textContent = `${files.length} tệp`;

            if (files.length === 0) {
                listEl.innerHTML = '<div style="font-size:12px; color:#64748b;">Chưa có tệp nào trong thư mục data/.</div>';
                return;
            }

            listEl.innerHTML = files.map(f => `
                <div class="admin-file-item ${currentSelectedAdminFile === f.name ? 'active' : ''}" onclick="selectAdminFile('${escapeHtml(f.name)}', ${f.is_editable})">
                    <div style="overflow: hidden; text-overflow: ellipsis; white-space: nowrap; max-width: 220px;">
                        <div style="font-weight: 600;">${f.extension === '.pdf' ? '📕' : '📄'} ${escapeHtml(f.name)}</div>
                        <div style="font-size: 11px; color: var(--text-secondary);">${(f.size / 1024).toFixed(1)} KB · ${f.modified}</div>
                    </div>
                    ${f.is_editable ? '<span style="font-size: 11px; color: var(--primary-color); font-weight:600;">Sửa</span>' : '<span style="font-size: 11px; color: #94a3b8;">PDF</span>'}
                </div>
            `).join('');

            // Nếu chưa chọn tệp nào, tự động chọn tệp đầu tiên
            if (!currentSelectedAdminFile && files.length > 0) {
                const firstEditable = files.find(f => f.is_editable) || files[0];
                selectAdminFile(firstEditable.name, firstEditable.is_editable);
            }
        } catch (e) {
            listEl.innerHTML = `<div style="font-size:12px; color:#dc2626;">Lỗi tải tệp: ${e.message}</div>`;
        }
    }

    async function selectAdminFile(fileName, isEditable) {
        currentSelectedAdminFile = fileName;
        document.getElementById('adminCurrentFileName').textContent = fileName;
        const deleteBtn = document.getElementById('adminDeleteFileBtn');
        const saveBtn = document.getElementById('adminSaveFileBtn');
        const textarea = document.getElementById('adminFileContent');
        const metaInfo = document.getElementById('adminFileMetaInfo');

        deleteBtn.style.display = 'inline-flex';

        // Đánh dấu active trong danh sách
        document.querySelectorAll('.admin-file-item').forEach(el => {
            if (el.textContent.includes(fileName)) el.classList.add('active');
            else el.classList.remove('active');
        });

        if (!isEditable) {
            textarea.value = `[Tệp định dạng PDF: ${fileName}]\n\nHệ thống đã trích xuất văn bản từ tệp PDF này và nạp vào vector database lúc server khởi động.\nĐể cập nhật nội dung PDF, hãy tải lên tệp PDF mới cùng tên để ghi đè hoặc đổi tên tệp.`;
            textarea.disabled = true;
            saveBtn.disabled = true;
            metaInfo.textContent = 'Chỉ đọc (PDF)';
            syncLineNumbers();
            updateEditorStats();
            return;
        }

        textarea.disabled = false;
        saveBtn.disabled = false;
        metaInfo.textContent = 'Đang tải nội dung...';
        textarea.value = 'Đang tải nội dung tệp...';

        const token = getAdminToken();
        try {
            const res = await fetch(`/api/admin/files/${encodeURIComponent(fileName)}`, {
                headers: { 'Authorization': `Bearer ${token}` }
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Không tải được nội dung');
            textarea.value = data.content || '';
            const charCount = (data.content || '').length;
            metaInfo.textContent = `${charCount.toLocaleString()} ký tự`;
            syncLineNumbers();
            updateEditorStats();
        } catch (e) {
            textarea.value = `Lỗi tải nội dung: ${e.message}`;
            metaInfo.textContent = 'Lỗi';
        }
    }

    async function handleAdminSaveFile() {
        if (!currentSelectedAdminFile) {
            showAdminToast('Vui lòng chọn một tệp để lưu.', 'error');
            return;
        }
        const token = getAdminToken();
        const saveBtn = document.getElementById('adminSaveFileBtn');
        const content = document.getElementById('adminFileContent').value;

        saveBtn.disabled = true;
        saveBtn.textContent = '⏳ Đang lưu & Nạp RAG...';

        try {
            const res = await fetch(`/api/admin/files/${encodeURIComponent(currentSelectedAdminFile)}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify({ content })
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Lưu tệp thất bại');
            showAdminToast(data.message || 'Đã lưu và đồng bộ thành công!', 'success');
            if (data.chunks_count !== undefined) {
                document.getElementById('adminChunksBadge').textContent = `⚡ Chunks: ${data.chunks_count}`;
            }
            loadAdminFiles();
        } catch (e) {
            showAdminToast(`Lỗi: ${e.message}`, 'error');
        } finally {
            saveBtn.disabled = false;
            saveBtn.textContent = '💾 Lưu và Cập nhật vào Bot';
        }
    }

    async function handleAdminFileUpload(event) {
        const file = event.target.files[0];
        if (!file) return;

        const token = getAdminToken();
        const statusText = document.getElementById('uploadStatusText');
        statusText.textContent = `Đang tải lên "${file.name}"...`;

        const formData = new FormData();
        formData.append('file', file);

        try {
            const res = await fetch('/api/admin/upload', {
                method: 'POST',
                headers: { 'Authorization': `Bearer ${token}` },
                body: formData
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Tải lên thất bại');
            showAdminToast(data.message || 'Tải lên thành công!', 'success');
            statusText.textContent = `✅ Đã tải lên "${file.name}"`;
            currentSelectedAdminFile = file.name;
            loadAdminFiles();
            loadAdminStatus();
        } catch (e) {
            statusText.textContent = `❌ ${e.message}`;
            showAdminToast(`Lỗi: ${e.message}`, 'error');
        } finally {
            event.target.value = '';
        }
    }

    async function handleAdminDeleteCurrentFile() {
        if (!currentSelectedAdminFile) return;
        if (!confirm(`Bạn có chắc chắn muốn xóa tệp "${currentSelectedAdminFile}" khỏi hệ thống dữ liệu?`)) {
            return;
        }
        const token = getAdminToken();
        try {
            const res = await fetch(`/api/admin/files/${encodeURIComponent(currentSelectedAdminFile)}`, {
                method: 'DELETE',
                headers: { 'Authorization': `Bearer ${token}` }
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Xóa tệp thất bại');
            showAdminToast(data.message || 'Đã xóa tệp thành công!', 'success');
            currentSelectedAdminFile = null;
            document.getElementById('adminCurrentFileName').textContent = 'Chưa chọn tệp';
            document.getElementById('adminFileContent').value = '';
            document.getElementById('adminDeleteFileBtn').style.display = 'none';
            loadAdminFiles();
            loadAdminStatus();
        } catch (e) {
            showAdminToast(`Lỗi: ${e.message}`, 'error');
        }
    }

    async function triggerReindex() {
        const token = getAdminToken();
        showAdminToast('Đang đồng bộ lại toàn bộ vector database...', 'info');
        try {
            const res = await fetch('/api/admin/reindex', {
                method: 'POST',
                headers: { 'Authorization': `Bearer ${token}` }
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Đồng bộ thất bại');
            showAdminToast(`Đã đồng bộ thành công: ${data.stats.chunks || 0} đoạn!`, 'success');
            document.getElementById('adminChunksBadge').textContent = `⚡ Chunks: ${data.chunks_count || 0}`;
        } catch (e) {
            showAdminToast(`Lỗi: ${e.message}`, 'error');
        }
    }
    /* ===== ADMIN EDITOR HELPERS ===== */

    /** Cập nhật thanh thống kê bên dưới editor */
    function updateEditorStats() {
        const ta = document.getElementById('adminFileContent');
        const el = document.getElementById('adminEditorStats');
        if (!ta || !el) return;
        const chars = ta.value.length;
        const lines = ta.value === '' ? 0 : ta.value.split('\n').length;
        el.textContent = `${chars.toLocaleString()} ký tự · ${lines.toLocaleString()} dòng`;
    }

    /** Vẽ số thứ tự dòng trong sidebar */
    function syncLineNumbers() {
        const ta = document.getElementById('adminFileContent');
        const lnEl = document.getElementById('adminLineNumbers');
        if (!ta || !lnEl) return;
        const lineCount = ta.value === '' ? 1 : ta.value.split('\n').length;
        // Chỉ cập nhật khi số dòng thay đổi để tránh reflow không cần
        const current = lnEl.children.length;
        if (current === lineCount) return;
        if (lineCount > current) {
            const frag = document.createDocumentFragment();
            for (let i = current + 1; i <= lineCount; i++) {
                const s = document.createElement('span');
                s.textContent = i;
                frag.appendChild(s);
            }
            lnEl.appendChild(frag);
        } else {
            while (lnEl.children.length > lineCount) {
                lnEl.removeChild(lnEl.lastChild);
            }
        }
    }

    /** Đồng bộ cuộn giữa line numbers và textarea */
    function syncLineNumbersScroll() {
        const ta = document.getElementById('adminFileContent');
        const lnEl = document.getElementById('adminLineNumbers');
        if (ta && lnEl) lnEl.scrollTop = ta.scrollTop;
    }

    /** Xử lý phím tắt trong editor */
    function handleEditorKeydown(e) {
        // Ctrl+S / Cmd+S → Lưu file
        if ((e.ctrlKey || e.metaKey) && e.key === 's') {
            e.preventDefault();
            handleAdminSaveFile();
            return;
        }
        // Tab → indent 4 khoảng (không mất focus)
        if (e.key === 'Tab') {
            e.preventDefault();
            const ta = e.target;
            const start = ta.selectionStart;
            const end = ta.selectionEnd;
            ta.value = ta.value.substring(0, start) + '    ' + ta.value.substring(end);
            ta.selectionStart = ta.selectionEnd = start + 4;
            updateEditorStats();
            return;
        }
    }

    /** Phím Escape đóng dashboard */
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            const dash = document.getElementById('adminDashboardModal');
            if (dash && dash.classList.contains('active')) {
                closeAdminDashboard();
            }
        }
    });

    marked.setOptions({ breaks: true });

    /** Markdown + công thức LaTeX (KaTeX), có lọc XSS */
    function renderRich(text) {
        const codes = [];
        const maths = [];

        // 0) Giữ nguyên code (tránh nhầm $ trong code là công thức)
        let s = text.replace(/```[\s\S]*?```|`[^`\n]+`/g, m => `@@C${codes.push(m) - 1}@@`);

        // 1) Tách công thức ra trước khi Markdown kịp ăn mất dấu "\"
        const stash = (tex, display) => `@@M${maths.push({ tex, display }) - 1}@@`;
        s = s
            .replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => stash(t, true))
            .replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => stash(t, true))
            .replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => stash(t, false))
            .replace(/(?<![\\$\d])\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\d)/g, (_, t) => stash(t, false));

        // 2) Trả code về chỗ cũ
        s = s.replace(/@@C(\d+)@@/g, (_, i) => codes[+i]);

        // 3) Markdown -> HTML, lọc XSS
        const html = DOMPurify.sanitize(marked.parse(s));

        // 4) Trả công thức về, render bằng KaTeX
        return html.replace(/@@M(\d+)@@/g, (_, i) => {
            const { tex, display } = maths[+i];
            try {
                return katex.renderToString(tex.trim(), { displayMode: display, throwOnError: false });
            } catch {
                return tex;
            }
        });
    }
    function handleKeyPress(event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    }

    function scrollToBottom() {
        const chatBox = document.getElementById("chatBox");
        setTimeout(() => {
            chatBox.scrollTop = chatBox.scrollHeight;
        }, 50);
    }

    function renderCitations(sources, provider, model, latencyMs) {
        if (!sources || sources.length === 0) return "";

        let html = '<details class="citations"><summary>📚 Xem nguồn trích dẫn</summary>';

        sources.forEach(s => {
            html += `
                <div class="citation-item">
                    <div class="src">
                        📄 ${s.source || "Nguồn"} — độ liên quan: ${s.distance || "N/A"}
                    </div>
                    <div>"${s.snippet || ""}..."</div>
                </div>
            `;
        });

        if (provider && provider !== "none") {
            html += `
                <div class="model-tag">
                    ⚙ ${provider} (${model || "LLM"}) — ${latencyMs || 0} ms
                </div>
            `;
        }

        html += "</details>";
        return html;
    }


    document.addEventListener("keydown", function(event) {
        if (event.key === "Escape") {
            // Đóng lớp trên cùng trước (lightbox nằm trên thư viện ảnh)
            if (document.getElementById("imgModal").classList.contains("active")) { closeImage(); return; }
            closeGallery();
            closeDocuments();
            return;
        }
        if (document.getElementById("imgModal").classList.contains("active")) {
            if (event.key === "+" || event.key === "=") zoomImage(1.25);
            else if (event.key === "-") zoomImage(1 / 1.25);
            else if (event.key === "0") resetZoom();
        }
    });

    async function sendMessage() {
        const inputField = document.getElementById("queryInput");
        const chatBox = document.getElementById("chatBox");
        const sendBtn = document.getElementById("sendBtn");

        const query = inputField.value.trim();

        if (!query) return;

        // Hiển thị câu hỏi của người dùng
        const userMsgDiv = document.createElement("div");
        userMsgDiv.className = "message user";
        userMsgDiv.textContent = query;
        chatBox.appendChild(userMsgDiv);

        // Xóa ô nhập và khóa giao diện
        inputField.value = "";
        inputField.disabled = true;
        sendBtn.disabled = true;

        scrollToBottom();

        // Hiển thị hiệu ứng đang trả lời
        const typingDiv = document.createElement("div");
        typingDiv.className = "typing";
        typingDiv.id = "typingIndicator";

        typingDiv.innerHTML = `
            <span></span>
            <span></span>
            <span></span>
        `;

        chatBox.appendChild(typingDiv);
        scrollToBottom();

        try {
            const response = await fetch(
                "/chat",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        query: query
                    })
                }
            );

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}`);
            }

            const data = await response.json();

            const markdownText =
                data.answer || "Không nhận được phản hồi từ hệ thống.";

            const sources = data.sources || [];
            const provider = data.provider || "none";
            const model = data.model || "";
            const latencyMs = data.latency_ms || 0;

            typingDiv.remove();

            // Tạo bong bóng trả lời
            const botMsgDiv = document.createElement("div");
            botMsgDiv.className = "message bot";
            const imagesHtml = renderImages(data.images);
            // Trước
            //const contentHtml = marked.parse(markdownText);

            // Sau
            const contentHtml = renderRich(markdownText);

            const citationsHtml = renderCitations(
                sources,
                provider,
                model,
                latencyMs
            );

            botMsgDiv.innerHTML = contentHtml + imagesHtml + citationsHtml;

            chatBox.appendChild(botMsgDiv);
        } catch (error) {
            console.error("Lỗi gửi tin nhắn:", error);

            typingDiv.remove();

            const errorDiv = document.createElement("div");
            errorDiv.className = "message bot";
            errorDiv.style.color = "#dc2626";
            errorDiv.textContent =
                "❌ Đã xảy ra lỗi khi kết nối với máy chủ. Vui lòng thử lại sau.";

            chatBox.appendChild(errorDiv);
        } finally {
            inputField.disabled = false;
            sendBtn.disabled = false;
            inputField.focus();

            scrollToBottom();
        }
    }
</script>
</body>
</html>