import Toybox.Application;
import Toybox.Lang;
import Toybox.WatchUi;

class ChanghoCheonmunApp extends Application.AppBase {

    private var mView as ChanghoCheonmunView? = null;

    function initialize() {
        AppBase.initialize();
    }

    function onStart(state as Dictionary?) as Void {
    }

    function onStop(state as Dictionary?) as Void {
    }

    function getInitialView() as [Views] or [Views, InputDelegates] {
        var view = new ChanghoCheonmunView();
        mView = view;
        return [ view ];
    }

    // Garmin Connect 앱에서 글자 언어 설정을 바꾸면 바로 반영
    function onSettingsChanged() as Void {
        if (mView != null) {
            mView.onSettingsChanged();
        }
    }
}

function getApp() as ChanghoCheonmunApp {
    return Application.getApp() as ChanghoCheonmunApp;
}
