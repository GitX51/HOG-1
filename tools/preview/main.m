#import <UIKit/UIKit.h>
#include <stdlib.h>
#import <GameController/GameController.h>
#import <objc/runtime.h>
@interface GCController (P) @end
@implementation GCController (P)
+ (NSArray *)p_none { return @[]; }
@end
UIViewController *front_ios_root(void); bool dm_show_launcher(void *vc, void (*done)(void));
static void done(void) {}
@interface S : UIResponder <UIWindowSceneDelegate>
@property (nonatomic, strong) UIWindow *window; @end
@interface Bk : UIViewController @end
@implementation Bk
- (UIInterfaceOrientationMask)supportedInterfaceOrientations { return UIInterfaceOrientationMaskLandscapeRight; }
- (BOOL)prefersStatusBarHidden { return YES; }
@end
@implementation S
- (void)scene:(UIScene *)scene willConnectToSession:(UISceneSession *)s options:(UISceneConnectionOptions *)o {
    self.window = [[UIWindow alloc] initWithWindowScene:(UIWindowScene *)scene];
    BOOL pad = getenv("PREV") && !strcmp(getenv("PREV"), "pad");
    self.window.rootViewController = pad ? front_ios_root() : [Bk new]; [self.window makeKeyAndVisible];
    if (pad) { UIImageView *v = [[UIImageView alloc] initWithImage:[UIImage imageWithContentsOfFile:[NSBundle.mainBundle.resourcePath stringByAppendingPathComponent:@"dm/launcher_bg.jpg"]]];
        v.contentMode = UIViewContentModeScaleAspectFill; v.frame = self.window.rootViewController.view.bounds; v.autoresizingMask = 18; [self.window.rootViewController.view insertSubview:v atIndex:1]; [[self.window.rootViewController valueForKey:@"game"] setHidden:YES];
        dispatch_after(dispatch_time(0, 1500000000), dispatch_get_main_queue(), ^{ for (UIView *w in self.window.rootViewController.view.subviews) NSLog(@"PREVIEW %@ %@", w.class, NSStringFromCGRect(w.frame)); }); }
    else dispatch_async(dispatch_get_main_queue(), ^{ dm_show_launcher((__bridge void *)self.window.rootViewController, done); });
}
@end
@interface A : UIResponder <UIApplicationDelegate> @end
@implementation A
- (UISceneConfiguration *)application:(UIApplication *)a configurationForConnectingSceneSession:(UISceneSession *)s options:(UISceneConnectionOptions *)o { UISceneConfiguration *c = [[UISceneConfiguration alloc] initWithName:@"Default" sessionRole:s.role]; c.delegateClass = S.class; return c; }
@end
int main(int c, char **v) { method_exchangeImplementations(class_getClassMethod(GCController.class, @selector(controllers)), class_getClassMethod(GCController.class, @selector(p_none))); setenv("DM_MOTION", "0", 1); setenv("DM_TOUCH_HAPTICS", "0", 1); @autoreleasepool { return UIApplicationMain(c, v, nil, @"A"); } }
